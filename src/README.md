# Retained predecessor source / 历史前端源码

`src/` 仅保留旧根入口的 [translations module](scripts/translations.js)，由 [固定历史主页](https://github.com/lostlight530/welcome-to-github/blob/c66a34537832f91d93f5efc82e15813397943b9c/index.html#L483) 引用

当前根入口采用内联翻译，Yearbook 使用其独立 [翻译文件](../public/yearbook/src/scripts/translations.js)；活动构建与部署边界见 [public-surface](../docs/public-surface/README.md)

历史源码按旧身份保留，真实来源纠错或明确退役审查才触发修改，不把旧目录当成现行前端构建依赖
