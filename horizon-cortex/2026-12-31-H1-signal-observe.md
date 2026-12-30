# H1 — 2026-12-31 / Context token origin and copied-context reset boundary

## CORTEX_RUN_HEADER
Task ID: H1
Canonical Identity: welcome/horizon/H1
Loop Stage: Observe
Host Repository: welcome-to-github
Logical Date: 2026-12-31
Logical Timezone: Asia/Shanghai
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Status: VERIFIED_SOURCE_SCOPE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython fixed source and local 3.12.16 runtime
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_HOST_EVIDENCE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 277df8e76fa3aa80cb749813af8c8afdd418ace5
Source tree: 190c4d78f8356b4351348e2704f5793a445ceeb5
Environment: CPython 3.12.16

## INPUT_RECORD
[Predecessor](2026-12-30-H1-signal-observe.md) preserves its own December 30 observation; this is a new bounded control on a different condition
[Current evidence contract](EVIDENCE_POLICY.md)

## EXTERNAL_SOURCE_RECORDS
Source: [CPython fixed implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c)
Blob: `e5899219daac8c934bbb6c328885ea158cbd8cc7`
Evidence Tier: PRIMARY_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY

The fixed native C implementation checks token context object identity before resetting; a copied context can carry the same binding without being the token's origin

## RAW_SIGNAL_LOG

Falsifiable expectation: If equal bindings authorize reset in a copied context, resetting the original token inside that copy must succeed; the negative control instead checks exact exception and both bindings

```python
import contextvars,sys,json
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
v=contextvars.ContextVar('v',default='unset')
token=v.set('bound'); copied=contextvars.copy_context()
def attempt():
 try: v.reset(token)
 except ValueError: return ['ValueError',v.get()]
 return ['accepted',v.get()]
foreign=copied.run(attempt); current=v.get();v.reset(token)
rows=[foreign,current,v.get(),copied.run(v.get)]
print(json.dumps(rows));assert rows==[['ValueError','bound'],'bound','unset','bound']
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output (UTC):
```text
START 2026-12-30T16:22:21.407382+00:00 3.12.16
[["ValueError", "bound"], "bound", "unset", "bound"]
END 2026-12-30T16:22:21.407604+00:00
```

## BOUNDARY_CHECK
Boundary Violation: NO
相同的局部绑定不等于相同的 Context 对象，局部 token 不等于外部动作授权
No host production, external effect, independent scientific acceptance, or native scheduler run is claimed

## NEXT_HANDOFF
Second-stage orientation only after accepted main readback; test reuse of a token in the original context separately
