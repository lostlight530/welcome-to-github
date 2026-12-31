# H1 — 2027-01-01 / ContextVar fallback and explicit binding identity

## CORTEX_RUN_HEADER
Task ID: H1
Canonical Identity: welcome/horizon/H1
Loop Stage: Observe
Host Repository: welcome-to-github
Logical Date: 2027-01-01
Logical Timezone: Asia/Shanghai
Agent: Relay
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
Source main: 4a366abc373c4bea4e1f8ac415fd54806f125943
Source tree: fe791973268c7bf91f5e6ef7000470b3aea450c7
Environment: CPython 3.12.16

## INPUT_RECORD
[December 31 H1](2026-12-31-H1-signal-observe.md) and [H2](2026-12-31-H2-horizon-orient.md) concern reset token origin and consumption, retaining their own observation windows; today's research distinguishes implicit fallback from a present context binding
[Current evidence policy](EVIDENCE_POLICY.md)

## EXTERNAL_SOURCE_RECORDS
Source ID: CPYTHON-CONTEXT-2c2462af
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c
Blob: `e5899219daac8c934bbb6c328885ea158cbd8cc7`
Source: [CPython API implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L195-L245) and [Context mapping lookup](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L574-L590)
Evidence Tier: PRIMARY_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Documentation: [fixed CPython contextvars documentation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/contextvars.rst); Blob `2a79dfe8f81e26eb5a47599c25902fc7f5354b3a`, same publisher, actual source read on January 1 Shanghai

ContextVar.get first resolves a binding and can fall back to the variable's declared default. Context mapping lookup examines the stored entry; absence can yield a different outcome even when the effective value is equal

## RAW_SIGNAL_LOG

Falsifiable hypothesis: if equal effective values prove equal explicit context membership, contexts with absent and explicit identical bindings must report the same membership and mapping readback

```python
import contextvars,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
status=contextvars.ContextVar('status',default='ready')
empty=contextvars.Context()
bound=contextvars.Context()
bound.run(status.set,'ready')
rows=[]
for label,ctx in [('absent',empty),('explicit',bound)]:
    rows.append([label,ctx.run(status.get),status in ctx,ctx.get(status,'missing')])
print(json.dumps(rows,separators=(',',':')))
assert rows==[['absent','ready',False,'missing'],['explicit','ready',True,'ready']]
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output (UTC)
```text
START 2026-12-31T16:22:24.347897+00:00 3.12.16
[["absent","ready",false,"missing"],["explicit","ready",true,"ready"]]
END 2026-12-31T16:22:24.348012+00:00
```

## BOUNDARY_CHECK
Boundary Violation: NO
Both effective reads returned ready. Only the explicit context contained the variable, and its mapping lookup returned ready; the absent context returned the sentinel missing. This is an explicit presence distinction, not a claim either context is authorized for an external action
No host runtime, external effect, native scheduler execution or independent scientific acceptance claimed

## NEXT_HANDOFF
After accepted same-day H1 main readback, orient a separate control on whether resetting a token preserves the distinction between a prior absence and a prior explicit binding of the same default value
