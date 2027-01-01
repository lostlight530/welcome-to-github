# Public surface build and verification tools / 公开展示构建工具

| 文件 | 现行职责 |
| --- | --- |
| [verify-welcome-public-surface.mjs](verify-welcome-public-surface.mjs) | 构建产物路由、资源与研究阅读控件状态检查，验证五核心和 Brain 源码入口，区分根研究入口及 Yearbook |
| [yearbook-tailwind.config.cjs](yearbook-tailwind.config.cjs) | Yearbook 独立样式构建配置 |
| [yearbook-tailwind.css](yearbook-tailwind.css) | 样式生成输入，不是最终部署 CSS |

依据 [公开展示维护合同](../docs/public-surface/README.md) 与 [根 package.json](../package.json) 修改和验证；仅实际构建、路由或视觉资源变化触发维护，不改个人 Yearbook 历史正文
