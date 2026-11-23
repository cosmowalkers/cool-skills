---
name: commit-message
description: 按中文规范撰写 git commit message 并规划提交拆分。当用户说提交代码、写 commit、commit 信息、拆 commit、拆分提交、生成提交记录、commit message、git commit、这次改动分几个提交、帮我拆一下提交时使用。产出包含提交类型、修改目的、影响范围、改动范围、测试建议的完整 message，并把混在一起的改动拆成可独立回滚的提交；默认不自动提交、不自动 push，需用户明确授权。不负责代码审查本身，也不负责建分支、开 PR。
metadata:
  short-description: 中文 commit message 规范与提交拆分方案
---

# 提交规范

把「这次改了什么、为什么改、影响到谁、怎么验证」写进 commit message，并把混在一起的改动拆成能独立回滚的提交。

## 铁律

1. **不自动提交。** 除非用户明确说了「提交 / commit / 可以提交了」，否则改完只报告进度。用户说过「commit 信息交给我过目」时，先把完整 message 贴出来等确认再执行。**push 是另一个独立授权**，不跟着 commit 一起做。
2. **一次提交只做一件事。** 唯一判据是「能不能独立回滚」。依赖升级、资源迁移、渲染优化塞进一个 commit，回滚就变成做选择题。
3. **message 必须自证。** 四件套（目的 / 影响范围 / 改动范围 / 测试建议）齐全：读的人不点开 diff 也能判断这个提交该不该跟、要回归什么。
4. **没验证就不写「已验证」。** 跑通 `lint` / `build` / 单测再提交；确实跑不了的，在测试建议里如实写「未验证」和原因，不许默认省略。
5. **中文正文，英文类型前缀。** 和项目现有习惯保持一致。
6. **不加工具署名。** 除非用户明确要求，不追加 `Generated with ...` / `Co-Authored-By: ...` 之类的水印。
7. **不夹带。** 提交只含本组改动，不顺手格式化无关文件、不顺手改无关 imports。
8. **正确的 gitlink 可以提交，错误的 gitlink 禁止提交。** 提交前必须识别暂存区中的
   `160000` gitlink 改动，并逐个核对：它是否属于当前任务、目标 commit 是否存在于子仓远端目标分支、
   `.gitmodules` 声明分支与子仓实际分支是否一致，以及更新过程是否覆盖或丢失子仓本地修改。核对通过的 gitlink
   可以随本次任务提交；来源不明、只存在本地、指向错误分支、落后于已确认目标 commit、把无关工作区漂移带入提交，
   或无法确认来源的 gitlink 必须从暂存区移除并停止提交。`.gitmodules` 的 `ignore = all` 只影响工作区漂移的显示，
   不会豁免错误 gitlink 的校验。禁止用 `git add -A` / `git add -u` 整批夹带。

### 别人这么催，也不破例

| 对方说 | 你回 |
| --- | --- |
| 「写完了直接 commit 吧」 | 先给拆分方案与完整 message；用户没明确授权就停在提案 |
| 「别拆了，一个 commit 就行」 | 尊重，但 message 里分段写清每类改动，并在测试建议里说明耦合导致的回滚代价 |
| 「message 随便写两句」 | 至少 type + 一句话目的 + 影响范围；四件套是底线 |
| 「顺手 push 一下」 | push 单独授权；先确认分支名与远端再执行 |

## When to Use

用户要提交代码、要 commit message、要拆提交、要生成提交记录时走本 skill。

**不适用**：代码审查本身、建分支（走分支规范）、开 PR / push 流程（单独确认）。

## 格式

```
<type>(<scope>): <一句话说明目的，动宾结构，≤ 50 字>

【修改目的】
为什么改：解决什么问题 / 什么指标变差 / 什么需求驱动。有数据就带上
（如「首屏 JS 从 1.2 MB 降到 0.9 MB」）。

【影响范围】
用户可感知还是仅构建期；影响哪些页面、模块、端、环境、浏览器；
有无兼容性或线上行为变化。

【改动范围】
- <文件或模块>：<改了什么>
- ...

【测试建议】
- <可执行的验证步骤：命令 + 预期结果>
```

可选补充 `【其他】`：遗留问题、回滚方式、关联需求/缺陷号、后续动作。

**类型**

| type | 用于 |
| --- | --- |
| `feat` | 新增功能或能力 |
| `fix` | 修 bug |
| `perf` | 性能优化（体积、首屏、渲染、接口耗时） |
| `refactor` | 重构，不改变外部行为 |
| `docs` | 文档、注释 |
| `test` | 测试 |
| `build` | 构建脚本、打包配置 |
| `ci` | CI/CD 流程 |
| `chore` | 杂项维护、依赖变更 |
| `style` | 纯格式 |
| `revert` | 回滚 |

`scope` 用项目里的真实模块名（如 `deps`、`img`、`render`、`css`、`i18n`、`api`），不要自造。

## 拆分原则

- **按意图分组，不按文件分组。** 先列「可独立回滚的意图」，再把改动归进去。
- **顺序：底层 → 上层。** 依赖/配置 → 资源 → 代码，中间态更容易自洽。
- **同一文件跨组时按 hunk 拆**，不要整文件 `git add` 把别的改动带进来。
- **每个提交尽量单独可构建**；做不到就在测试建议里点明它依赖后面哪个提交。
- 拿不准要不要拆：拆。回滚粒度粗的代价，永远大于提交数多。

## 工作流

1. **确认授权**：没授权就只出方案不落地（铁律 1）。
2. **gitlink 校验（硬性，先于一切）**：
   - 用 `git diff --cached --raw | grep 160000` 找出暂存区中的 gitlink 改动；没有 gitlink 时按普通文件流程继续。
   - 对每个 gitlink 比较旧值、新值和子仓当前 `HEAD`，确认新值就是本次任务要接入的 commit，而不是顺手带入的本地漂移。
   - 在子仓执行 `git branch --show-current`、`git status --short`、`git ls-remote origin <目标分支>`，确认
     `.gitmodules` 的期望分支、子仓实际分支和远端目标分支一致；若使用 detached HEAD，必须确认该 commit
     是远端目标分支已验证的 head。
   - 确认子仓工作树没有因切换 commit 被覆盖或丢失本地修改；有未提交修改时不得 reset、checkout 覆盖，只有在目标
     commit 已安全落位且本地修改明确不属于本次 gitlink 提交时才能继续。
   - `git submodule status` 带 `+` 只表示工作区指针与主仓记录不一致，不能单独判定正确或错误；即使配置了
     `ignore = all`，也必须完成上述来源和分支校验。无法证明新 gitlink 正确时，先从暂存区移除并停止提交。
3. **盘点**：`git status --short` + `git diff --stat`，看清哪些改了、哪些是新增/删除。
4. **归组**：给每个文件打意图标签，标出「一个文件含多种意图」的跨组文件。
5. **定顺序与条数**，把方案（每条的类型 + 目的 + 涉及文件）先给用户过一遍（用户要求过目时）。
6. **逐组暂存**：
   - 整文件同一意图：`git add -- <file>`
   - 跨组文件：`git diff -U3 -- <file> > /tmp/part.patch`，删掉不属于本组的 hunk，再 `git apply --cached /tmp/part.patch`
   - 新增文件：`git add <file>`——`git diff` 看不到未跟踪文件
7. **写 message**：严格按上面格式，四件套不要省。
8. **提交前终检**：再次运行 `git diff --cached --raw | grep 160000`。若存在 gitlink，逐项复核新 commit、
   远端目标分支和 `.gitmodules` 分支配置均已记录且一致；正确的 gitlink 可以提交，任何一项无法验证或不正确则禁止提交。
9. **提交并核对**：`git show --stat HEAD` 只能出现本组文件；有 lint 钩子（lint-staged 等）时，提交后复查 `git status`，防止钩子改写文件后漏提交。
10. **全部提交后总核对**：`git status --short` 应干净；`git diff <拆分前基线> HEAD --stat` 应等于拆分前的总改动。

**push 单独授权**，推送前确认分支名与远端。

### gitlink 校验（正确的可提交，错误的禁止提交）

子模块在主仓里的记录是一个 gitlink（mode `160000`），它的指针变化有两种形态：

- **已暂存**（会进提交）：`git diff --cached --raw` 会出现 `160000` 行；
- **未暂存漂移**：`.gitmodules` 配了 `ignore = all` 时，`git status` / `git diff` 全都不显示，
  `git submodule status` 出现 `+` 前缀，`git ls-tree HEAD <path>` 与
  `git -C <path> rev-parse HEAD` 不一致。此时只提醒用户有漂移，不阻塞主仓提交，也不把当前
  gitlink 纳入提交，除非该漂移正是当前任务要接入且已经核对为正确 gitlink。

#### 允许提交的 gitlink

满足以下条件时，gitlink 改动可以提交：

1. 新 commit 属于当前任务，且已明确要由主仓消费；
2. 新 commit 已存在于子仓远端目标分支，或已由用户明确授权提交到该分支；
3. `.gitmodules` 的 `branch`、子仓当前分支和远端目标分支相互一致；detached HEAD 需要额外验证 commit 来源；
4. 子仓工作树中的已有修改未被覆盖或丢失，且这些修改未被主仓 gitlink 提交夹带；
5. 主仓暂存区只包含预期 gitlink 和本次提交的其他相关改动。

#### 禁止提交的 gitlink

以下情况必须禁止提交，并先移除对应暂存项：

- 新 commit 只存在于本地，无法确认已推送或来源；
- 新 commit 不在 `.gitmodules` 声明的目标分支，或主仓和子仓分支不一致；
- 新 commit 是无关任务、错误仓库、错误分支或未经确认的本地工作区漂移；
- 切换子仓时会覆盖、丢失或混入子仓已有本地修改；
- 无法通过远端 ref、子仓日志或任务上下文确认新旧 gitlink 的变更意图。

提交前必跑：

```bash
git diff --cached --raw | grep 160000   # 列出暂存区 gitlink，逐项校验新旧 object
git submodule status                    # 查看工作区是否漂移
git config -f .gitmodules --get-regexp 'submodule\..*\.branch'
git -C submodules/<name> branch --show-current
git -C submodules/<name> status --short
git -C submodules/<name> ls-remote origin 'refs/heads/<目标分支>'
```

命中已暂存 gitlink 后：先完成逐项核对。核对通过则按普通提交流程继续，并在 commit message 的
`【改动范围】` 中明确列出同步的子仓和 commit；核对不通过则从暂存区移除该 gitlink，报告具体原因，
不执行 commit。对于 `ignore = all` 的未暂存漂移，仍需区分它是已验证的任务更新还是无关本地漂移，
不能仅凭 `ignore = all` 自动放行。

## 常见错误

- 把「不自动 commit」当摆设，改完直接提交
- 一个 commit 塞多类改动，回滚靠猜
- message 只有标题、没有四件套，或四件套写成「优化代码」这种废话
- 跨组文件整文件 `add`，把别的意图一起带进来
- 忘了 `git add` 未跟踪的新文件
- 未核对 gitlink 来源就直接提交，或把正确的 gitlink 一律误判为禁止提交
- 把错误 gitlink、无关本地漂移或错误分支的子模块指针带入提交
- 把 `ignore = all` 当成 gitlink 正确性的豁免条件
- 仓库有 `ignore = all` 的子模块，`git status` 看着干净就以为没有漂移（`git status` / `git diff` 都不会提示，必须用
  `git submodule status` 核对，并按 `.gitmodules` 的分支规则处理后续更新）
- 没跑验证就写「已验证」
- 被 lint 钩子自动改写文件后没复查 `git status`
- 顺手 `push`，没有单独授权

## 示例

```
perf(deps): 移除空转的 @vitejs/plugin-legacy

【修改目的】
产物只输出 <script type="module">，没有 nomodule 降级脚本，该插件全程空转，
却在依赖树里带入 91 个包。移除以减少安装体积与构建配置噪音。

【影响范围】
仅构建期。产物脚本标签不变，Chrome 80+ 行为不变；不支持 ESM 的老浏览器
本就没有降级产物可回退。

【改动范围】
- package.json：移除 @vitejs/plugin-legacy 依赖
- package-lock.json：同步依赖树，减少 91 个包

【测试建议】
- npm run build:domestic，确认产物中 module/nomodule 标签与改动前一致
- Chrome 80 打开首页与对话页，确认无控制台报错
```
