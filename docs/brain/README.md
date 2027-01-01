# NEXUS CORTEX 认知合成协议

> **"The evidence and knowledge layer of the lostlight portal."**

此目录维护一个有状态、可重建的知识图谱. 原始输入、规范活动账本、历史归档和临时 SQLite 索引承担不同职责，不把任何单一报告直接视为事实

## 系统架构

### 记忆层

- JSONL 是可审计的规范活动账本，不据此认证来源事实
- SQLite 是可删除并重建的查询索引
- 历史归档保持来源原貌，活动图谱只保留当前规范记录

### Cortex 引擎

- 提供知识检索、关系映射和结构指标
- 只从受约束的活动账本重建状态

### Scholar 结构扫描

- 使用 AST 映射当前代码结构
- 生成内容必须经过活动图谱规范化与写入边界检查

### Reason 推演

- PageRank 展示名称同时标明稳定实体 ID，同名节点不合并；七日历史增量在缺少规范事件时间时标为 NOT_MEASURED，索引重建时间不作为知识增量

- 计算知识密度、孤立节点和可验证的结构信号
- 输出是待审核的研究结果，不是来源真实性证明

### Nexus 生命周期

- 统一编排收割、投影、规范化、重建、推演与报告
- 拒绝未声明的写入路径
- 不提供公共网络服务或自动安全裁决

## 使用指南

所有命令通过 `nexus.py` 执行

### 更新与推演

```bash
# Map the current codebase through AST
python docs/brain/nexus.py ingest

# Calculate structural signals
python docs/brain/nexus.py ponder

# Run the local evolution cycle
python docs/brain/nexus.py evolve

# Synchronize approved profile sources
python docs/brain/nexus.py harvest
```

### 观察与读取

```bash
# Inspect current graph health
python docs/brain/nexus.py status

# Search indexed concepts
python docs/brain/nexus.py search "android"
```

### 清理与恢复

```bash
# Clear declared temporary cache targets
python docs/brain/nexus.py clean

# Rebuild SQLite from the canonical JSONL ledger
python docs/brain/nexus.py rebuild
```

### 当前运行合同（2026-12-27）

- `rebuild` 先完整校验活动 JSONL 的格式、必要字段、唯一实体及关系端点，再替换派生 SQLite 索引；输入异常时保留旧索引并报告失败，不把部分恢复当作成功
- `search` 的普通关键词采用字面前缀匹配，包括 `AND`、`OR`、`NOT`，不将普通词解释为布尔查询运算符
- 现行原生 Workflow 使用 Python 3.13，PR 与 main push 的只读验证和计划 Apply 是不同运行边界，不能将前者的通过写作后者已经执行
- 外部输入由 source_profiles.json 与 [现行摄取合同](inputs/ARCHIVE_AND_HARVESTER.md) 管理；新旧 Blob 原文比较与旧规范哈希验证分离，源码或正文的真实变化不因规范哈希相等而忽略，旧封存保持原样


### 索引清理与恢复的执行范围 / Index cleanup and rebuild

- `clean` 关闭本命令的 Cortex 连接后，只移除 `cortex.db` 及其 `-journal`、`-wal`、`-shm` 文件，不遍历输入、知识、记忆或独立研究目录；若任何目标为符号链接或非普通文件，清理函数在首次删除前拒绝
- `rebuild` 从 `knowledge/entities/` 与 `knowledge/relations/` 的活动 JSONL 完整预检，核验唯一实体 ID、唯一关系三元组及关系端点；校验失败先于索引替换，但通过预检后若写入阶段出错，并不保证保存旧索引；不改写原 JSONL
- **EN**: Cleanup removes the named SQLite index and sidecars only after closing the command's connection and validating those targets; it does not assert that other processes are disconnected. Rebuild validates the full active ledger before replacing the index; post-validation restore failure is not a rollback guarantee
- 实现：[nexus.py](nexus.py)；现有回归：[cleanup](../../tests/test_brain_cleanup_contract.py)、[runtime](../../tests/test_nexus_runtime_contract.py)；测试中的隔离输入不代表生产图谱验收

### 历史设计与现行实现的分界

- `AGENTS.md` 与 `SCHEMA.md` 保留早期治理原则和 Phase VII 时序模型，是受保护的设计与约束记录；其中 Trust Gateway、Slashing、绝对不可变等表述不构成当前运行时自动拦截、独立认证或全历史任意时点重建的证据
- 原 AGENTS 的 npm 限制及旧 src 翻译路径属于当时历史环境，当前 Python Core 仍保持标准库，Yearbook 的独立 npm 构建见 [现行展示边界](../public-surface/README.md)，当前授权见 [治理](../../governance/README.md)
- `intelligence/.gitkeep` 仅为原路径占位；原 system-state 已由 [Phase 01 原始系统状态](../../AGI/observation-history/phase-01/history/observations/system-state.md) 与 [固定清单](../../AGI/observation-history/phase-01/MANIFEST.json) 保管，不在旧路径重造现行状态
- `brain_config.json` 保留早期 Scholar 配置与来源白名单；当前 Scholar 加载配置，但实际扫描范围由代码中的保护路径和支持格式限定，现行外部摄取准入由 `source_profiles.json` 与 Harvester 验证控制，不将旧 whitelist 解释为现行来源许可
- `scholar.py` 执行有界静态结构抽取；`reason.py` 计算本地图结构与启发式提示，信任缺口仅指可读历史信任账本的 SUM(100 - score)，缺表、空表或查询失败显示 NOT_MEASURED，不证明真实 Trust Gateway 裁决；AST 源码回写未执行，不以 0% 成功率表示；非活动实体比例为 1 - 活动实体数 / 全部实体数，空分母为 NOT_MEASURED，旧 Compression Rate 字段保留原文，不等同字节压缩率；`evolution.py` 的 AST 变换验证停留在编译检查，明确不写回源码，完整索引重建由独立 `rebuild` 命令负责
- `checkout_eol_guard.py`、`document_hygiene.py`、`lifecycle_guard.py` 和 report hygiene 模块分别承担检出字节对账、规范数据维护、候选与回执检查、文档格式检查；各项通过均限于实际验证对象，不能替代科研语义验收
- `observation_contract.py` 声明观察任务的输入与预期输出，声明通过不等于实际执行；`factory.py` 与 `cortex.py` 负责持久写入及图谱操作，仍须遵循当前可复建账本与失败边界

## 图谱规则

[SCHEMA.md](./SCHEMA.md) 保留历史设计；活动账本校验以当前 [nexus.py](nexus.py) 的读取与恢复实现为准

- 历史证据不做破坏性覆写
- 活动关系必须指向活动实体
- 归档、活动账本和临时索引不得混用
- 自动生成结果必须保留可追溯来源和明确边界

## 自动化

`.github/workflows/nexus-life-cycle.yml` 在计划任务或相关代码变化时运行统一生命周期

只读验证检查当前 Python 文件、测试、活动账本与工作树；main 上的计划触发或明确启用 Apply 的手动触发才进入候选生成、来源同步、索引重建、结构分析及写入边界校验

仅满足 main 上的 Apply 触发条件且候选通过守卫时，才可提交声明范围内的生成产物；普通 push 与 PR 只验证，不写回仓库

## 安全边界

- 外部文档属于不可信输入，即使来源在允许列表中也不自动获得真实性
- 内容哈希只证明字节身份，不证明作者身份、授权或可信度
- 自动化验证不能替代人类 Review.
- 漏洞必须按照仓库根目录 [SECURITY.md](../../SECURITY.md) 私密报告


## First observation phase / 第一代观测历史

[Phase 01 accumulated research results and original evidence](../../AGI/observation-history/phase-01/README.md)

## Direct data navigation / 原生资料目录

[输入职责](inputs/README.md) · [知识账本职责](knowledge/README.md) · [报告与记忆职责](memories/README.md)

输入 current 及其子目录参与机器递归 Markdown 计数，旧 source-notices 与 archive、knowledge 账本叶级路径保持机器对象身份，不加入说明文件；intelligence 仅保留历史占位，原始归档入口已在上文说明
