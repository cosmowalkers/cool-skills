#!/usr/bin/env python3
"""校验 docs 知识页的正文结构、目录一致性、索引收录、本地链接和验证来源。"""

from __future__ import annotations

import argparse
import glob as globlib
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


TYPES = {"guide", "rules", "reference", "decisions", "gotchas"}


def parse_name_maps(values: list[str], flag: str) -> dict[str, Path]:
    result: dict[str, Path] = {}
    for value in values:
        name, separator, target = value.partition("=")
        if not separator or not name or not target:
            raise ValueError(f"{flag} 必须使用 NAME=PATH")
        result[name] = Path(target).expanduser().resolve()
    return result


def parse_common_maps(values: list[str]) -> dict[str, Path]:
    result = parse_name_maps(values, "--common-map")
    return {
        name: path if path.name == "docs" else path / "docs"
        for name, path in result.items()
    }


def remap_common_target(target: Path, common_maps: dict[str, Path]) -> Path:
    parts = target.parts
    for name, docs_root in common_maps.items():
        marker = ("submodules", name, "docs")
        for index in range(len(parts) - len(marker) + 1):
            if parts[index:index + len(marker)] == marker:
                suffix = Path(*parts[index + len(marker):])
                return (docs_root / suffix).resolve()
    return target


MD_LINK = re.compile(r"\]\(([^)#]+\.md)(?:#[^)]+)?\)")
BACKTICK = re.compile(r"`([^`\n]+)`")
REPO_PREFIX = re.compile(r"[A-Za-z0-9_-]+")
SOURCE_SECTION = re.compile(r"^##\s*(?:验证来源|证据)\s*$", re.MULTILINE)


def check_md_links(file: Path, common_maps: dict[str, Path],
                   errors: list[str]) -> None:
    """校验一个 Markdown 文件中的 .md 链接，目标优先按工作区实际位置解析
    （gitlink 检出的子模块为准），不存在时才回落到 --common-map。"""
    text = file.read_text(errors="replace")
    for match in MD_LINK.finditer(text):
        link = match.group(1)
        if urlparse(link).scheme:
            continue
        direct = (file.parent / link).resolve()
        if direct.exists():
            continue
        target = remap_common_target(direct, common_maps)
        if not target.exists():
            errors.append(f"{file}: 链接不存在: {link}")


def check_agents_md(root: Path, common_maps: dict[str, Path],
                    errors: list[str]) -> None:
    """校验仓库根 AGENTS.md 中指向 docs 的引用（Markdown 链接与
    反引号包裹的 docs/ 路径）。AGENTS.md 位于 docs 根之外，默认不被
    逐页扫描，这里单独补查。"""
    agents = root.parent / "AGENTS.md"
    if not agents.is_file():
        return
    check_md_links(agents, common_maps, errors)
    text = agents.read_text(errors="replace")
    for match in BACKTICK.finditer(text):
        token = match.group(1).strip()
        if not token.startswith("docs/") or not token.endswith(".md"):
            continue
        direct = (agents.parent / token).resolve()
        if direct.exists():
            continue
        target = remap_common_target(direct, common_maps)
        if not target.exists():
            errors.append(f"{agents}: 引用不存在: {token}")


def split_source_token(token: str) -> tuple[str | None, str]:
    """把验证来源 token 拆成 (仓库前缀 | None, 仓库相对路径)。

    支持 `repo:path`、`path:行号`、`repo:path:行号` 三种形态；
    含行号时先剥行号，再按「前缀为纯标识符（无 / 无 .）」判断仓库前缀。
    """
    line_ref = re.match(r"^(.*):(\d+)$", token)
    if line_ref and ("/" in line_ref.group(1) or "." in line_ref.group(1)):
        token = line_ref.group(1)
    prefix, separator, rest = token.partition(":")
    if separator and REPO_PREFIX.fullmatch(prefix):
        return prefix, rest
    return None, token


def expand_braces(pattern: str) -> list[str]:
    """展开单层 {a,b} 花括号占位。"""
    match = re.search(r"\{([^{}]+)\}", pattern)
    if not match:
        return [pattern]
    variants = []
    for option in match.group(1).split(","):
        variants.extend(expand_braces(
            pattern[:match.start()] + option + pattern[match.end():]))
    return variants


def source_exists(repo_root: Path, rel: str) -> bool:
    """判断验证来源路径在仓库中是否存在，支持目录、/**、* 与 {a,b}。"""
    rel = rel.strip().removeprefix("./")
    if not rel or "<" in rel or ">" in rel:
        return True
    if rel.endswith("/**"):
        base = repo_root / rel[:-3].rstrip("/")
        return base.is_dir() and any(base.iterdir())
    for variant in expand_braces(rel):
        variant = variant.rstrip("/")
        if any(char in variant for char in "*?"):
            if not globlib.glob(str(repo_root / variant), recursive=True):
                return False
        elif not (repo_root / variant).exists():
            return False
    return True


def check_sources(page: Path, repo_root: Path, repo_name: str,
                  repo_maps: dict[str, Path], errors: list[str],
                  skipped: set[str]) -> None:
    """校验页面 `## 验证来源` / `## 证据` 节中反引号路径的存在性。"""
    text = page.read_text(errors="replace")
    section = SOURCE_SECTION.search(text)
    if not section:
        return
    body = text[section.end():]
    next_heading = re.search(r"^##\s", body, re.MULTILINE)
    if next_heading:
        body = body[:next_heading.start()]
    candidates: list[tuple[str, str | None, str]] = []
    for match in BACKTICK.finditer(body):
        token = match.group(1).strip()
        # 只校验可定位的仓库相对路径：必须含目录分隔；排除 alias、
        # 表达式、版本号和代码标识符等无法映射到文件系统的写法。
        if (" " in token or token.startswith(("http://", "https://"))
                or any(char in token for char in "()=\"$")
                or token.startswith(("@", "~", "/"))):
            continue
        prefix, rel = split_source_token(token)
        if not rel or "/" not in rel:
            continue
        segments = [seg for seg in rel.rstrip("/").split("/") if seg]
        if "." in segments[0]:
            # 首段含 . 的是域名（cdn.scnet.cn/...）或属性路径（menuMap.first/...）
            continue
        if not any("." in seg or "*" in seg or "?" in seg or "{" in seg
                   for seg in segments):
            # 纯目录路径（无扩展名、无 glob）多为逻辑分组描述，
            # 且目录级归属变化低频，不做存在性校验
            continue
        candidates.append((token, prefix, rel))
    valid_tokens: list[str] = []
    pending: list[tuple[str, str | None, str]] = []
    for token, prefix, rel in candidates:
        if prefix is None or prefix == repo_name:
            if source_exists(repo_root, rel):
                valid_tokens.append(rel)
            else:
                pending.append((token, prefix, rel))
        elif prefix in repo_maps:
            if source_exists(repo_maps[prefix], rel):
                valid_tokens.append(rel)
            else:
                pending.append((token, prefix, rel))
        else:
            skipped.add(prefix)
    for token, _prefix, rel in pending:
        # 描述性简写：同页已有一个通过校验的更长来源以其结尾时不报
        if any(valid.rstrip("/").endswith("/" + rel.rstrip("/"))
               for valid in valid_tokens):
            continue
        errors.append(f"{page}: 验证来源不存在: {token}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", required=True, type=Path)
    parser.add_argument("--check-links", action="store_true")
    parser.add_argument(
        "--common-map",
        action="append",
        default=[],
        metavar="NAME=PATH",
        help="把主仓 submodules/NAME/docs 映射到 canonical common",
    )
    parser.add_argument(
        "--include-artifacts",
        action="store_true",
        help="校验 _discovery_review.md 等中间产物",
    )
    parser.add_argument(
        "--strict-associations",
        action="store_true",
        help="要求知识页存在 ## 关联 且至少包含一个 Markdown 链接",
    )
    parser.add_argument(
        "--check-sources",
        action="store_true",
        help="校验 ## 验证来源 / ## 证据 中反引号路径在仓库中是否存在",
    )
    parser.add_argument(
        "--repo-map",
        action="append",
        default=[],
        metavar="NAME=PATH",
        help="为验证来源的跨仓前缀提供仓库根目录映射，可重复传入",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    if not root.is_dir():
        print(f"目录不存在: {root}", file=sys.stderr)
        return 2

    errors: list[str] = []
    try:
        common_maps = parse_common_maps(args.common_map)
        repo_maps = parse_name_maps(args.repo_map, "--repo-map")
    except ValueError as exc:
        parser.error(str(exc))
    pages = sorted(
        p for p in root.rglob("*.md")
        if "node_modules" not in p.parts
        and p.name not in {"README.md", "log.md"}
        and (args.include_artifacts or not p.name.startswith("_"))
    )
    index_text = (root / "README.md").read_text() if (root / "README.md").exists() else ""
    index_links = {
        match.group(1)
        for match in re.finditer(r"\]\(([^)#]+\.md)(?:#[^)]+)?\)", index_text)
    }
    repo_root = root.parent
    skipped_prefixes: set[str] = set()

    for page in pages:
        text = page.read_text()
        body = text
        is_artifact = page.name.startswith("_")
        if text.startswith("---\n"):
            errors.append(f"{page}: 禁止使用 YAML frontmatter")
        if not body.strip():
            errors.append(f"{page}: 正文为空")
        if not is_artifact and page.parent.name not in TYPES:
            errors.append(f"{page}: 页面必须位于 guide/rules/reference/decisions/gotchas 目录")
        if not is_artifact and re.search(
            r"(?:来源|source)\s*[:：]\s*(?:code-scan|扫描结果|跨仓扫描|skill-catalog)\b",
            body,
            re.IGNORECASE,
        ):
            errors.append(f"{page}: 验证来源不能使用扫描过程占位符")
        relative = page.relative_to(root).as_posix()
        if not is_artifact and relative not in index_links:
            errors.append(f"{page}: 未在 README.md 中找到精确索引链接")
        if args.strict_associations and not is_artifact:
            association = body.split("## 关联", 1)[1] if "## 关联" in body else ""
            if not association or not re.search(
                r"\]\([^)]+\.md(?:#[^)]+)?\)", association
            ):
                errors.append(f"{page}: 缺少有效的 ## 关联 链接")
        if args.check_links:
            check_md_links(page, common_maps, errors)
        if args.check_sources and not is_artifact:
            check_sources(page, repo_root, repo_root.name, repo_maps,
                          errors, skipped_prefixes)

    if args.check_links:
        # README.md 是索引页，本身不参与逐页检查，但它自己的链接需要校验；
        # AGENTS.md 在 docs 根之外，引用 docs 路径也要单独补查。
        readme = root / "README.md"
        if readme.is_file():
            check_md_links(readme, common_maps, errors)
        check_agents_md(root, common_maps, errors)

    if errors:
        print("\n".join(f"- {error}" for error in errors))
        return 1
    summary = f"通过: {root}（{len(pages)} 个知识页面）"
    if skipped_prefixes:
        summary += f"；未提供 --repo-map 而跳过的跨仓前缀: {', '.join(sorted(skipped_prefixes))}"
    print(summary)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
