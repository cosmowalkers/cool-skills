# d2r-cli — 设计稿转 React 组件内部工具

把 Figma 设计稿（带标注）转成可直接运行的 React + TypeScript 组件代码。已在前端组内部运行半年。

## 使用数据（截至 2026-11）

- 接入项目数：12 个（营销站 5、中后台 4、H5 3）
- 累计生成组件：340+ 个，其中 289 个（85%）直接入库或轻微调整后入库
- 视觉还原度抽检：92%（像素 diff < 2% 记为通过）
- 新页面首屏开发平均耗时：从 3.5 天降到 1.4 天（-60%）
- 周均调用：210 次

## 架构

流水线：Figma API 拉取 → 设计稿 AST → 中间表示（IR）→ 组件生成器 → 代码产出

- Figma API 拉取：节点树 + 设计 token（色板 / 字号 / 间距）
- AST → IR：识别布局模式（Flex / Grid）、重复结构去重合并
- 组件生成器：React 18 + TS + CSS Modules；支持 fusion / antd 两套主题体系（模板可换）
- 代码产出：目录结构、import 语句、Storybook story 文件

## 安装与使用

```bash
npm i -g @internal/d2r-cli   # 内部 registry
d2r init
d2r pull <figma-url>
d2r gen --theme antd          # 产物在 src/generated/
```

标注约定：Figma 图层命名 `c:组件名` / `skip:` / `loop:` 三种前缀。

## 已知限制

- 复杂交互逻辑不生成（只有静态结构 + 基础状态钩子）
- 大画板（>200 节点）渲染超时，需要分块处理
- iOS / Android 设计稿规范不统一时，营销站项目要先跑 `lint:figma`

## FAQ

Q: 生成代码质量如何？A: ESLint 内置，85% 入库率来自直接入库 + 轻微调整的统计。
Q: 学习成本高吗？A: 半天内上手，12 个项目零专人支持。
