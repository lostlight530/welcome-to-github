# 特殊专题｜2026-12-30 Runner group 回填与后续运行排队的证据谱系

## 记录信息

- 记录 ID: PX-S-20261230-P04
- 记录类型: 特殊专题
- 事件日期: 2026-12-30
- 实际核验日期: 2026-12-31
- 独立时间窗口: 2026-12-31
- 案例 ID: P-04
- Research Surface: runner group config revision / backfill / update event / queue partition / job assignment
- 实验类型: retrospective bounded public evidence procedure
- 当前状态: 部分 / PARTIAL
- 前序记录: [同期 Daily](../../records/2026-12/2026-12-30.md)
- 关联记录: [CASES](../../CASES.md)
- Record Provenance: NATIVE_SPECIAL / retrospective public source review, not event-day execution
- 原始发布者集合: GitHub Status
- 独立来源数量: 1
- Evidence Identity Tuple: publisher=GitHub Status; incident=2cybvqg9d47d; incident=7tc25rmr251l; surface=runner group config revision / backfill / update event / queue partition / job assignment; observed=2026-12-31
- Current State Cut: 2026-12-31 Asia/Shanghai, public report only

## 研究摘要

12月30日12:13 UTC 调查 Actions runner group 设置更新延迟；14:49 UTC 公告称后续设置正常，但遗漏更新仍回填；16:09 UTC 报告回填完成，16:21 UTC 标记解决

本次核验两项相关公告、一个原始发布者；由后者明确说明与前一缓解措施的关系，从可直接支持的事件范围导出明确的证据身份边界；不把当前公开页面写成实时执行回执

## 研究问题

旧 runner group 设置回填的状态是否足以证明后续任一 Actions job 已分配 runner、实际运行且结果有效？

## 可证伪假设

- 支持条件: 当前公告只直接支持其已声明的对象、状态及时间范围，缺少任务、产物或消费对象级绑定证据时不得扩大命题
- 推翻条件: 同一研究对象的可信原始记录提供任务、对象及相应状态的精确身份和有效覆盖，使待判命题可逐项验证

## 历史背景

专题日期沿用来源首次事件归属日，实际访问为2026-12-31；UTC 公告时点与风险或操作窗口分别保留，不据公告时刻倒推个体真实开始时间；12月31日的公开回读不重建早期页面内容

## 证据矩阵

| 证据 | 发布者 | 标题 | 页面时间 | 访问日期 | 链接 | 支持事实 | 作用 | 限制 | 独立来源 | 动态页面 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | GitHub Status | Actions runner group 更新延迟 | 2026-12-30 12:13–16:21 UTC 公告 | 2026-12-31 | [官方来源](https://www.githubstatus.com/incidents/2cybvqg9d47d) | 14:49 UTC 新配置更新恢复；历史遗漏设置另行回填，16:09 UTC 回填完成更新，16:21 UTC incident resolved | 事件发布者自述 | 无逐 runner group 配置 revision、历史更改 ID 或逐作业分配记录 | YES | YES |
| E2 | GitHub Status | Actions runners 作业启动延迟 | 2026-12-30 20:05 至 12-31 00:19 UTC 公告 | 2026-12-31 | [官方来源](https://www.githubstatus.com/incidents/7tc25rmr251l) | 20:53 UTC 说明前一故障的缓解措施增加 runner 更新事件量，形成消费者积压；事件源19:36 UTC 停止增加，后续缓解、队列排空、最终恢复 | 事件发布者自述 | 无实际每一 partition、job、runner assignment 或 repository workload 的独立读数 | NO，同一 publisher | YES |
| R1 | Parallax | 同期 Daily | 2026-12-30 | 2026-12-31 | [本仓同期主题](../../records/2026-12/2026-12-30.md) | 研究背景 | internal context | 不证明供应商事件 | NO | 固定引用语境 |

## Identity boundary

两个 incident ID 同属 GitHub publisher，不是两个独立发布者；runner group 设置 revision、回填事件、下游 update queue、partition watermark、job ID、runner allocation 与真实执行回执分离

## 控制条件

固定前后两 incident 的公告身份与供应商已明确披露的因果关系；比较 config backfill 和 job assignment 两个目标命题，不将相邻日期标签当作额外因果证据

## 实验设计

NO_DIRECT_EXPERIMENT. 对所列公开页面进行有界事实读取及 proposition-level evidence check；不调用真实产品、受控试验或受影响账户

- 对照 A: 公告确证事件范围、阶段及其明确限制
- 对照 B: 从同一已取得来源寻找具体对象级事实，缺少身份/有效覆盖保持 UNKNOWN，而非假设已有试验结果

## 原始观测

- 12月30日12:13 UTC 调查 Actions runner group 设置更新延迟；14:49 UTC 公告称后续设置正常，但遗漏更新仍回填；16:09 UTC 报告回填完成，16:21 UTC 标记解决
- 12月30日20:05 UTC 新 incident 调查作业启动延迟；20:53 UTC 更新明确说明前一 incident 缓解增加 runner update events，消费积压，额外事件产生源于19:36 UTC 停止
- 12月30日后续开始扩大缓解；12月31日00:11 UTC 公告称仅一 partition 队列尚未清除，00:19 UTC 新事件最终标记解决

## 试验比较

| 对照 | 核心判断 | 使用证据 | 判断边界 |
| --- | --- | --- | --- |
| A | 供应商事件级声明 | E1、E2 | 当前来源支持，保留已宣布事件阶段 |
| B | 指定对象的持续状态、完整性或历史真实性 | 同一公开证据集 | 未提供逐对象绑定事实，UNKNOWN |

本表是已读证据对照，不是生产 replay 或受控 Trial

## 历史比较

[10月30日 GitHub 重试风暴与队列排空](../2026-10/2026-10-30-github-retry-storm-queue-drain.md)为早期事件映射；当前两公告具有供应商明确披露的相关关系，不能因此将十月事件视为同一事故

## 指标结果

公告的 UTC 时点与最后未清除一 partition 的叙述可核对；未给出全 partition 数、排队 job 分母、作业成功率，不计算全局完成百分比

## 反例检查

设置回填处置完全结束但下游处理速率仍不足，后续 runner 分配持续延迟；即使分配成功也不必然证明工作流运行完成或对应输出有效

## 暂时结论

PARTIAL / NO_CONCLUSION 对具体执行和持续状态不升级；当前报告可支持事件级命题，但不能替代对象级证据

## 与 Daily 的关系

12/30 Daily 研究聚合零值及缺失分母，12/31 Daily 研究 NULL 成员；仅是本仓方法背景而不是 Actions 排队故障实测；[同期 Daily](../../records/2026-12/2026-12-30.md)只提供研究时间及语义锚点，不更改当时记录

## AGI-scale relevance boundary

长期自主任务需要保留 runner group config revision / backfill / update event / queue partition / job assignment 的身份与各自时间覆盖，来源关系不充分时拒绝把较宽的恢复说明投射到具体对象；不是 AGI capability claim

## 历史关系

事件日 2026-12-30；实际核验 2026-12-31，与同日[已有 Daily](../../records/2026-12/2026-12-31.md)共享执行日期窗口；新增一个 Special batch，新增 Daily、独立时间窗口、Trial、CASE support、NOTES finding 均为 0

## 复验条件

获取具体 runner group revision、回填追踪 ID、queue partition 和每项 job 分配/启动/结束及输出的可核对回执；确认顺序、适用对象及水位后方可升级命题

## 验证结果

EXECUTED: 2026-12-31 official public report read and bounded proposition comparison
NOT_EXECUTED: actual affected-task replay, independent second publisher verification or controlled runtime experiment
结构检查作为本次交付回执单独核验，不是产品事实的独立复现
