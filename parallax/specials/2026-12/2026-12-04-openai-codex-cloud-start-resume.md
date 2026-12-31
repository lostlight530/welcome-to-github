# 特殊专题｜2026-12-04 Codex Cloud 启动与恢复的任务身份

## 记录信息

- 记录 ID: PX-S-20261204-P04
- 记录类型: 特殊专题
- 事件日期: 2026-12-04
- 实际核验日期: 2026-12-31
- 独立时间窗口: 2026-12-31
- 案例 ID: P-04
- Research Surface: Codex Cloud task ID / start attempt / resume attempt / task state
- 实验类型: retrospective bounded public evidence procedure
- 当前状态: 部分 / PARTIAL
- 前序记录: [同期 Daily](../../records/2026-12/2026-12-04.md)
- 关联记录: [CASES](../../CASES.md)
- Record Provenance: NATIVE_SPECIAL / retrospective public source review, not event-day execution
- 原始发布者集合: OpenAI Status
- 独立来源数量: 1
- Evidence Identity Tuple: publisher=OpenAI Status; incident=01M917EE0Y1DMFPWYC5PNV4KP1; surface=Codex Cloud task ID / start attempt / resume attempt / task state; observed=2026-12-31
- Current State Cut: 2026-12-31 Asia/Shanghai, public report only

## 研究摘要

12月4日公告确认启动与恢复云任务时出现间歇性错误

本次核验一项公告、一个原始发布者，从可直接支持的事件范围导出明确的证据身份边界；不把当前公开页面写成实时执行回执

## 研究问题

同一任务的重启、恢复及后续服务状态是否能替代对原始 attempt 或持久产物的证据核验？

## 可证伪假设

- 支持条件: 当前公告只直接支持其已声明的对象、状态及时间范围，缺少任务、产物或消费对象级绑定证据时不得扩大命题
- 推翻条件: 同一研究对象的可信原始记录提供任务、对象及相应状态的精确身份和有效覆盖，使待判命题可逐项验证

## 历史背景

专题日期沿用来源首次事件归属日，实际访问为2026-12-31；页面显示日期未明示时区，本次只记日级公告顺序，不计算 UTC 时间差；12月31日的公开回读不重建早期页面内容

## 证据矩阵

| 证据 | 发布者 | 标题 | 页面时间 | 访问日期 | 链接 | 支持事实 | 作用 | 限制 | 独立来源 | 动态页面 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | OpenAI Status | Codex Cloud 启动与恢复间歇错误 | 2026-12-04 至 12-07，页面未明确时区 | 2026-12-31 | [官方来源](https://status.openai.com/incidents/01M917EE0Y1DMFPWYC5PNV4KP1) | 12月4日调查启动/恢复间歇错误，同日进入 monitoring；12月7日标记 resolved | 事件发布者自述 | 没有单项任务、实际尝试、状态历史或恢复结果的读数 | YES | YES |
| R1 | Parallax | 同期 Daily | 2026-12-04 | 2026-12-31 | [本仓同期主题](../../records/2026-12/2026-12-04.md) | 研究背景 | internal context | 不证明供应商事件 | NO | 固定引用语境 |

## Identity boundary

服务事件 ID、具体 task ID、原 start attempt、后 resume attempt、任务持久化 checkpoint 与最终产物对象身份各自分离；本次仅直接读取第一个对象

## 控制条件

保持同一供应商事件源及 task 类型，分别检验『服务当前可用』与『某旧 task 及其产物连续恢复』两个命题；后者需要 task/attempt/revision 绑定的证据

## 实验设计

NO_DIRECT_EXPERIMENT. 对所列公开页面进行有界事实读取及 proposition-level evidence check；不调用真实产品、受控试验或受影响账户

- 对照 A: 公告确证事件范围、阶段及其明确限制
- 对照 B: 从同一已取得来源寻找具体对象级事实，缺少身份/有效覆盖保持 UNKNOWN，而非假设已有试验结果

## 原始观测

- 12月4日公告确认启动与恢复云任务时出现间歇性错误
- 当日监测更新称云端已运行正常，继续观察复发，并开展降低复发可能性与影响的改进
- 12月7日公告最终标记恢复；页面没有标出受影响组件，不能据此推出无影响或全部任务均恢复

## 试验比较

| 对照 | 核心判断 | 使用证据 | 判断边界 |
| --- | --- | --- | --- |
| A | 供应商事件级声明 | E1 | 当前来源支持，保留已宣布事件阶段 |
| B | 指定对象的持续状态、完整性或历史真实性 | 同一公开证据集 | 未提供逐对象绑定事实，UNKNOWN |

本表是已读证据对照，不是生产 replay 或受控 Trial

## 历史比较

[9月14日托管会话恢复](../2026-09/2026-09-14-openai-agents-managed-session-recovery.md)已提出聚合恢复与会话身份分离；新对象是 Codex Cloud start/resume，不能把不同产品、事件与 task 混成同一证据

## 指标结果

供应商三阶段公告与两个日期边界可见；个体任务分母、成功率、重复执行率均 NOT_APPLICABLE / UNKNOWN，不将跨日期跨度当作准确故障时长

## 反例检查

如果原任务在故障窗口内实际进入已运行状态而客户端未得响应，恢复成功或新任务响应可能对应不同 attempt；没有相同 checkpoint 和产物 revision 不得判定同一执行

## 暂时结论

PARTIAL / NO_CONCLUSION 对具体执行和持续状态不升级；当前报告可支持事件级命题，但不能替代对象级证据

## 与 Daily 的关系

12/04 Daily 的 incarnation 与 revision 分离为相邻问题背景，不是对 Codex Cloud 的运行实验；[同期 Daily](../../records/2026-12/2026-12-04.md)只提供研究时间及语义锚点，不更改当时记录

## AGI-scale relevance boundary

长期自主任务需要保留 Codex Cloud task ID / start attempt / resume attempt / task state 的身份与各自时间覆盖，来源关系不充分时拒绝把较宽的恢复说明投射到具体对象；不是 AGI capability claim

## 历史关系

事件日 2026-12-04；实际核验 2026-12-31，与同日[已有 Daily](../../records/2026-12/2026-12-31.md)共享执行日期窗口；新增一个 Special batch，新增 Daily、独立时间窗口、Trial、CASE support、NOTES finding 均为 0

## 复验条件

获得 task ID、attempt ID、原始 checkpoint 与恢复后产物 revision 的直接公开回执，按明确时间覆盖重放；无这些对象则保持 UNKNOWN

## 验证结果

EXECUTED: 2026-12-31 official public report read and bounded proposition comparison
NOT_EXECUTED: actual affected-task replay, independent second publisher verification or controlled runtime experiment
结构检查作为本次交付回执单独核验，不是产品事实的独立复现
