# H1 — 2026-12-28 / 活动 Context 重入边界与顺序复用分别判定

## CORTEX_RUN_HEADER
Task ID: H1
Canonical Identity: welcome/horizon/H1
Loop Stage: Observe
Host Repository: welcome-to-github
Logical Date: 2026-12-28
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Source Status: VERIFIED_SOURCE_SCOPE
Current Path Status: REVIEW_CANDIDATE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython v3.12.16 immutable source commit 2c2462afc5d978d31f3d073001fc202d269917ff
Source Authority For Claim: PRIMARY_LIBRARY_DOCUMENTATION_AND_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE
Local Incident Evidence: NOT_ESTABLISHED
Source main: bc8b60cc15eb0ee4f8c6f30c2a207a6dff55d18c
Actual execution UTC: 2026-12-27T16:27:42.758878+00:00–2026-12-27T16:27:42.759703+00:00
Environment: CPython 3.12.16

## INPUT_RECORD

昨日 H1 观察异常退出时 Context 恢复及绑定保留，H2 区分 Context 恢复与效果回执.今日转向同一 Context 进入状态的互斥边界，不重复旧的 Token 跨 Context 或复用控制，亦不把顺序复用误解为并发安全.

- [前一日 observation](https://github.com/lostlight530/welcome-to-github/blob/bc8b60cc15eb0ee4f8c6f30c2a207a6dff55d18c/horizon-cortex/2026-12-27-H1-signal-observe.md)
- [现行证据合同](https://github.com/lostlight530/welcome-to-github/blob/bc8b60cc15eb0ee4f8c6f30c2a207a6dff55d18c/horizon-cortex/EVIDENCE_POLICY.md)；固定主干树 `d902af06a3e59b25adc76d07730a022b6b5f17b1`
- 本次为当前日期独立有界本地研究，不替代原生 NEXUS 调度、独立维护 A1/A2 或另一研究生产者

## EXTERNAL_SOURCE_RECORDS

Source ID: CPYTHON-31216-CONTEXT-ENTRY
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/contextvars.rst#L188-L191
Evidence Tier: PRIMARY_API_DOCUMENTATION_AND_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Uncertainty: host runtime, real authorization, external effect acceptance and independent third-party replication not assessed

文档 blob 2a79dfe8f81e26eb5a47599c25902fc7f5354b3a，固定 [Python/context.c](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L118-L167) blob e5899219daac8c934bbb6c328885ea158cbd8cc7，进入时检查 ctx_entered，退出时清除该标志.同一个对象活跃状态与该对象能否在未来重新使用是两个时点.

## RAW_SIGNAL_LOG

可证伪假设：同一 Context 仅在同时活跃时拒绝重入，退出后顺序使用仍可成功.控制分别改变同一或不同对象、同线程或第二线程、活跃或已退出状态；线程间用 Event 门闸，不靠固定 sleep 推断时序

| 控制 | 观测结果 |
|---|---|
| 同线程递归进入活跃 A | RuntimeError，当前 A 保留 |
| 在 A 内进入 B | B；退出后恢复 A |
| A 退出后再次进入 | A；调用方仍 outside |
| 另一线程持有 A，当前线程再次进入 A | RuntimeError |
| 释放门闸并确认线程结束后进入 A | A |

核心复现：

```python
from contextvars import Context, ContextVar
from threading import Event, Thread
v=ContextVar("scope", default="outside")
a,b=Context(),Context()
a.run(v.set,"A"); b.run(v.set,"B")
def nested():
    try: a.run(v.get)
    except RuntimeError: assert v.get()=="A"
    else: raise AssertionError("recursive entry accepted")
    assert b.run(v.get)=="B" and v.get()=="A"
a.run(nested)
assert v.get()=="outside" and a.run(v.get)=="A"
entered,release=Event(),Event()
failures=[]
def holder():
    def hold():
        entered.set(); assert release.wait(3)
    try: a.run(hold)
    except Exception as exc: failures.append(exc)
t=Thread(target=holder); t.start(); assert entered.wait(3)
try:
    try: a.run(v.get)
    except RuntimeError: pass
    else: raise AssertionError("concurrent entry accepted")
finally: release.set(); t.join(3)
assert not failures and not t.is_alive() and a.run(v.get)=="A"
```

上述实际运行退出 0，五种对照满足预期.可观察的互斥对象为 Context 而不是任意外部资源；顺序重新进入也不代表已获得真实工具调用权限或恢复先前效果.

## DELIVERY_REVALIDATION

Post-A1/A2 delivery preflight reread the current main `fcd4f9d23e7960c9bbee0abbec2b0300ae53cdfe`, tree `a9b9c0e157f60b55628f3854ea2d8e463e2215f3`. Original research source main and actual execution time above remain unchanged. Current evidence-policy, checker, prior native source identities match the original source pin; no Dec28 same-task path was present in that fresh complete tree

## NEXT_HANDOFF

H2 只能在本日 H1 实际独立接受并从新 main 回读精确 blob 后执行.建议测试拒绝重入后，对一个外部于 Context 的合成操作标记是否有影响，保留共享/独立资源边界与阴性对照.

## BOUNDARY_CHECK

Boundary Violation: NO
本地合成控制仅支持文档及实际 CPython 版本条件，未执行宿主改动、调度、网络、真实授权或独立第三方复核
