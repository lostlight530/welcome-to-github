# H1 — 2026-12-29 / 延迟执行的线程桥接与调用时上下文分离

## CORTEX_RUN_HEADER
Task ID: H1
Canonical Identity: welcome/horizon/H1
Loop Stage: Observe
Host Repository: welcome-to-github
Logical Date: 2026-12-29
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Source Status: VERIFIED_SOURCE_SCOPE
Current Path Status: REVIEW_CANDIDATE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython v3.12.16 immutable source commit 2c2462afc5d978d31f3d073001fc202d269917ff
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 716e3cc5507916e22560615cdb5c341ff2778d57
Actual execution UTC: 2026-12-28T16:17:23.153578+00:00–2026-12-28T16:17:23.184530+00:00
Environment: CPython 3.12.16

## INPUT_RECORD

12/28 的活跃 Context 互斥与顺序复用之后，本次研究 coroutine 创建与 worker context 捕获时点；今日的局部研究不重复此前原生记录，实际执行日期仅限本时点

- [前一日 observation](https://github.com/lostlight530/welcome-to-github/blob/716e3cc5507916e22560615cdb5c341ff2778d57/horizon-cortex/2026-12-28-H1-signal-observe.md)
- [现行证据合同](https://github.com/lostlight530/welcome-to-github/blob/716e3cc5507916e22560615cdb5c341ff2778d57/horizon-cortex/EVIDENCE_POLICY.md)；固定主干树 `82d08e21cda52604d8c7678e26fa20738187bc85`
- 当前替代执行、NEXUS 自动化和独立维护 A1/A2 各自建账，不等同于宿主生产或全天完成

## EXTERNAL_SOURCE_RECORDS

Source ID: CPYTHON-31216-TO-THREAD-CAPTURE
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/threads.py
Evidence Tier: PRIMARY_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Uncertainty: host runtime, real authorization, external effect acceptance and independent replication not assessed

Lib/asyncio/threads.py 的 Git blob 为 `db048a8231de166e2af4f2e06092d98def9b1703`，790 bytes；固定 Git Tree 与实际取得字节重算一致；固定 CPython 源码 `to_thread` 在 coroutine 正文内调用 `copy_context()` 再将 `ctx.run` 交给 executor，而不是由函数调用表达式在尚未开始执行的 coroutine 中提前固定上下文；这限定了实际执行的采集点，不证明线程对目标权限或效果拥有任何额外授权

## RAW_SIGNAL_LOG

可证伪假设：如果 to_thread 调用时已经固定当前 ContextVar 值，则先创建 coroutine 再变更绑定并等待时，线程不可能见到新值；实际在本地执行，可由以下完整控制及其结果检验；没有真实业务输入或远端调用

| control | worker value | caller value |
| --- | --- | --- |
| bare-coroutine | await | await |
| task-scheduled | scheduled | later |
| explicit-context | captured | current |

```python
import asyncio, contextvars, sys, json
from datetime import datetime, timezone
async def main():
    v=contextvars.ContextVar("v",default="unset")
    rows=[]
    v.set("create")
    c=asyncio.to_thread(v.get)
    v.set("await")
    rows.append(("bare-coroutine",await c,v.get()))
    v.set("scheduled")
    t=asyncio.create_task(asyncio.to_thread(v.get))
    v.set("later")
    rows.append(("task-scheduled",await t,v.get()))
    v.set("captured")
    old=contextvars.copy_context()
    v.set("current")
    t=asyncio.create_task(asyncio.to_thread(v.get),context=old)
    rows.append(("explicit-context",await t,v.get()))
    assert rows==[("bare-coroutine","await","await"),("task-scheduled","scheduled","later"),("explicit-context","captured","current")]
    print(json.dumps(rows))
print("START",datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
asyncio.run(main())
print("END",datetime.now(timezone.utc).isoformat())
```

实际原始输出：

```text
START 2026-12-28T16:17:23.153578+00:00 3.12.16
[["bare-coroutine", "await", "await"], ["task-scheduled", "scheduled", "later"], ["explicit-context", "captured", "current"]]
END 2026-12-28T16:17:23.184530+00:00
```

进程退出 0；观察只支持 CPython 3.12.16 本控制；未执行宿主 runtime、网络、真实权限、实际目标效果或独立科学复现

## NEXT_HANDOFF

H2 仅在本日 H1 正式接受并回读精确 blob 后执行；建议用明确发生的内存标记区分线程读到的 context、实际用户授权变量与不可回推的远端副作用

## BOUNDARY_CHECK

Boundary Violation: NO
本地合成控制不替代生产自动化，不建立真实权限、实际效果、宿主采用或外部独立证据
