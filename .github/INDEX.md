# GitHub repository infrastructure

此目录承载 GitHub 机器发现的工作流、Issue 模板与协作配置，不是研究产物或当前状态账本

- [Current native lifecycle](workflows/nexus-life-cycle.yml) — 实际生产合同与只读检查入口按其触发条件负责
- [Research record validation](workflows/verify-research-records.yml) — pull requests invoke the existing record checkers when their owning research paths change; no applicable periodic records is a valid outcome. Read-only validation does not certify research findings or change production schedules / 只读验证现有研究记录合同，不限制合法新增资产，不改变生产调度
- [Workflow directory](workflows/) — 机器发现 YAML 保持既有位置，其他历史备份不在此目录
- [Issue templates](ISSUE_TEMPLATE/) — GitHub 表单入口与反馈规则，模板不产生已执行事项

机器发现子目录只保留实际模板与工作流文件，不加入独立研究文档；仅实际工作流、门禁或协作规则变化触发维护，不改动当前调度
