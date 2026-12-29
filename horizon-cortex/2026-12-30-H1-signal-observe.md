# H1 — 2026-12-30 / Task context capture and child-local rebinding

## CORTEX_RUN_HEADER
Task ID: H1
Canonical Identity: welcome/horizon/H1
Loop Stage: Observe
Host Repository: welcome-to-github
Logical Date: 2026-12-30
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Status: VERIFIED_SOURCE_SCOPE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython 3.12.16 fixed source
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE
Local Incident Evidence: NOT_ESTABLISHED
Source main: ff76ba8189f75b3def640f9db8adf00317be19f2
Source tree: c01424dffaedcf3a9624e2c3efff4674f069bc2e
Environment: CPython 3.12.16

## INPUT_RECORD
[Predecessor](2026-12-29-H1-signal-observe.md) supplies the previous bounded comparison; today changes task-local binding instead of thread capture
[Current evidence contract](EVIDENCE_POLICY.md)

## EXTERNAL_SOURCE_RECORDS
Source: [CPython asyncio/tasks.py](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Lib/asyncio/tasks.py)
Blob: `0b22e28d8e04692bfd7e1611c0230204df49da19`
Evidence Tier: PRIMARY_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY

Task captures copy_context when no explicit context is supplied; scheduling uses task-local context, not necessarily current caller binding when it runs.

## RAW_SIGNAL_LOG

Falsifiable expectation: if the child uses live caller binding, it must observe changed; if child rebinding updates caller binding, caller becomes child.

```python
import asyncio,contextvars,sys,json
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
async def main():
 v=contextvars.ContextVar('v',default='unset'); v.set('parent'); gate=asyncio.Event()
 async def w():
  await gate.wait(); x=v.get(); v.set('child'); return [x,v.get()]
 t=asyncio.create_task(w()); v.set('changed'); gate.set(); r=await t; print(json.dumps([r,v.get()])); assert r==['parent','child'] and v.get()=='changed'
asyncio.run(main())
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0, raw output (UTC):
```text
START 2026-12-29T16:02:35.999962+00:00 3.12.16
[["parent", "child"], "changed"]
END 2026-12-29T16:02:36.001940+00:00
```

## BOUNDARY_CHECK
Boundary Violation: NO
任务上下文继承与调用方后续绑定分开，局部重绑定不证明外部授权或可变对象隔离
No host production, external effect, independent scientific acceptance, or native scheduler run is claimed

## NEXT_HANDOFF
Second-stage orientation only after exact acceptance and fresh current-main readback; use a distinct control to test shared mutable values vs rebinding.
