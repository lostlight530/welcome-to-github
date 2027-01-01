# Parallax research tools / 研究执行与复验工具

本目录是研究方法的执行、复核与结构校验入口，不是 Welcome 生产 Brain 或外部协议的运行时实现

| 工具 | 实际用途与原记录 |
| --- | --- |
| [check.py](check.py) | 当前结构检查器，检查路径、模板、链接及研究计数，不验证外部真值 |
| [test_audit_record_refs.py](test_audit_record_refs.py) | 审计引用与长期结论支持正则的回归测试，独立于全树检查 |
| [replay_attestation_20261017.py](replay_attestation_20261017.py) | [十月 17 日](../records/2026-10/2026-10-17.md) 证明声明与部署、策略、语义验收的模型边界 |
| [replay_retry_identity_20261018.py](replay_retry_identity_20261018.py) | [十月 18 日](../records/2026-10/2026-10-18.md) 重试身份、任务关联和效果回执的有界模型 |
| [replay_structured_version_20261019.py](replay_structured_version_20261019.py) | [十月 19 日](../records/2026-10/2026-10-19.md) JSON Schema 验证与合成协议门槛，不是实时服务验收 |
| [replay_sampling_lifecycle_20261020.py](replay_sampling_lifecycle_20261020.py) | [十月 20 日](../records/2026-10/2026-10-20.md) sampling 生命周期的确定性模型 |
| [research_weak_validator_2026_11_29.py](research_weak_validator_2026_11_29.py) | [十一月 29 日](../records/2026-11/2026-11-29.md) 本地 loopback HTTP 控制与 [原始 JSON](../evidence/2026-11-29-weak-validator.json) |
| [blocked_approval_controls_2026_12_10.py](blocked_approval_controls_2026_12_10.py) | [十二月 10 日](../records/2026-12/2026-12-10.md) 作用域批准与标记/效果分离 |
| [cancellation_controls_2026_12_11.py](cancellation_controls_2026_12_11.py) | [十二月 11 日](../records/2026-12/2026-12-11.md) 取消终态与清理完成分离 |
| [path_identity_controls_2026_12_12.py](path_identity_controls_2026_12_12.py) | [十二月 12 日](../records/2026-12/2026-12-12.md) 预检与实际使用目标身份 |

现行结构检查从仓库根执行 python -B parallax/tools/check.py；引用测试按其源文件说明单独执行

按实际研究控制、校验器变化或纠错需要更新；原研究脚本与原始输出须保留，后续重放是独立实际动作而不是历史执行重建；新目录说明不构成实验或证据，见 [方法](../METHOD.md)
