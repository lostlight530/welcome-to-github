# 特殊专题｜2026-12-15 私有 Skills 安装与指令实际加载的证据

## 记录信息

- 记录 ID: PX-S-20261215-P03
- 记录类型: 特殊专题
- 事件日期: 2026-12-15
- 实际核验日期: 2026-12-31
- 独立时间窗口: 2026-12-31
- 案例 ID: P-03
- Research Surface: installed skill ID / instruction revision / load event / effective context
- 实验类型: retrospective bounded public evidence procedure
- 当前状态: 部分 / PARTIAL
- 前序记录: [同期 Daily](../../records/2026-12/2026-12-15.md)
- 关联记录: [CASES](../../CASES.md)
- Record Provenance: NATIVE_SPECIAL / retrospective public source review, not event-day execution
- 原始发布者集合: OpenAI Status
- 独立来源数量: 1
- Evidence Identity Tuple: publisher=OpenAI Status; incident=01M9XP3AVEKE64AMNNWTR9T4TC; surface=installed skill ID / instruction revision / load event / effective context; observed=2026-12-31
- Current State Cut: 2026-12-31 Asia/Shanghai, public report only

## 研究摘要

12月15日供应商识别到部分已显示安装的私有插件 Skills 仍可能未进入实际指令加载

本次核验一项公告、一个原始发布者，从可直接支持的事件范围导出明确的证据身份边界；不把当前公开页面写成实时执行回执

## 研究问题

安装清单中的同一 skill 名称是否足以证明任务当时实际采用了对应 revision 的指令？

## 可证伪假设

- 支持条件: 当前公告只直接支持其已声明的对象、状态及时间范围，缺少任务、产物或消费对象级绑定证据时不得扩大命题
- 推翻条件: 同一研究对象的可信原始记录提供任务、对象及相应状态的精确身份和有效覆盖，使待判命题可逐项验证

## 历史背景

专题日期沿用来源首次事件归属日，实际访问为2026-12-31；页面显示日期未明示时区，本次只记日级公告顺序，不计算 UTC 时间差；12月31日的公开回读不重建早期页面内容

## 证据矩阵

| 证据 | 发布者 | 标题 | 页面时间 | 访问日期 | 链接 | 支持事实 | 作用 | 限制 | 独立来源 | 动态页面 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E1 | OpenAI Status | 私有插件 Skills 指令未加载 | 2026-12-15 至 12-16，页面未明确时区 | 2026-12-31 | [官方来源](https://status.openai.com/incidents/01M9XP3AVEKE64AMNNWTR9T4TC) | 12月15日确认部分私有插件 skill 的指令可能未被 ChatGPT 加载，即使显示已安装；随后渐进发布修复并于12月16日标记恢复 | 事件发布者自述 | 未提供受影响 skill 的私有内容、精确配置 revision、具体执行轨迹或任务效果 | YES | YES |
| R1 | Parallax | 同期 Daily | 2026-12-15 | 2026-12-31 | [本仓同期主题](../../records/2026-12/2026-12-15.md) | 研究背景 | internal context | 不证明供应商事件 | NO | 固定引用语境 |

## Identity boundary

安装登记对象、插件/skill 版本或 revision、加载回执、有效上下文、任务 attempt 与产出证据不可合并；本次没有读取任何私有 skill 指令

## 控制条件

保持同一个 skill identity 和授权范围，先判定安装名册存在，再判定指定 attempt 的指令注入及有效性；拒绝用前者补全后者

## 实验设计

NO_DIRECT_EXPERIMENT. 对所列公开页面进行有界事实读取及 proposition-level evidence check；不调用真实产品、受控试验或受影响账户

- 对照 A: 公告确证事件范围、阶段及其明确限制
- 对照 B: 从同一已取得来源寻找具体对象级事实，缺少身份/有效覆盖保持 UNKNOWN，而非假设已有试验结果

## 原始观测

- 12月15日供应商识别到部分已显示安装的私有插件 Skills 仍可能未进入实际指令加载
- 同日更新报告修复仍在逐步发布，部分使用者可能继续遇到加载问题
- 12月16日公告标记恢复；受影响公开组件为 ChatGPT Plugins

## 试验比较

| 对照 | 核心判断 | 使用证据 | 判断边界 |
| --- | --- | --- | --- |
| A | 供应商事件级声明 | E1 | 当前来源支持，保留已宣布事件阶段 |
| B | 指定对象的持续状态、完整性或历史真实性 | 同一公开证据集 | 未提供逐对象绑定事实，UNKNOWN |

本表是已读证据对照，不是生产 replay 或受控 Trial

## 历史比较

P-03 对关键证据缺失的保守判断适用于新证据身份；[8月28日来源边界](../2026-08/2026-08-28-x-ai-social-summary-source-boundary.md)同样要求声明的存在与实际来源支持分离

## 指标结果

安装状态与加载状态为类别变量；无安装总数、失败 skill 数、加载命中率或受影响任务分母，均保持 UNKNOWN

## 反例检查

一个 skill 在名册内但加载失败，task 仍可由其他上下文完成并产生貌似正确的结果；输出一致不能单独说明采用了该指令

## 暂时结论

PARTIAL / NO_CONCLUSION 对具体执行和持续状态不升级；当前报告可支持事件级命题，但不能替代对象级证据

## 与 Daily 的关系

[12/18 Daily](../../records/2026-12/2026-12-18.md)直接研究已保留规则、适用范围与实际采用回执的区分；它是合成规则模型，不是本事件的产品执行；[同期 Daily](../../records/2026-12/2026-12-15.md)只提供研究时间及语义锚点，不更改当时记录

## AGI-scale relevance boundary

长期自主任务需要保留 installed skill ID / instruction revision / load event / effective context 的身份与各自时间覆盖，来源关系不充分时拒绝把较宽的恢复说明投射到具体对象；不是 AGI capability claim

## 历史关系

事件日 2026-12-15；实际核验 2026-12-31，与同日[已有 Daily](../../records/2026-12/2026-12-31.md)共享执行日期窗口；新增一个 Special batch，新增 Daily、独立时间窗口、Trial、CASE support、NOTES finding 均为 0

## 复验条件

核对同一 skill ID、明确指令 revision、task attempt 的可见实际加载证明与适用区间；必要时测试无加载与正确加载的受控负对照，绝不据私有内容外推

## 验证结果

EXECUTED: 2026-12-31 official public report read and bounded proposition comparison
NOT_EXECUTED: actual affected-task replay, independent second publisher verification or controlled runtime experiment
结构检查作为本次交付回执单独核验，不是产品事实的独立复现
