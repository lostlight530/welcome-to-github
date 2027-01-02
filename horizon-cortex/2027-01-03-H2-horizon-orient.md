# H2 — 2027-01-03 / Token reuse and variable identity

## CORTEX_RUN_HEADER
Task ID: H2
Canonical Identity: welcome/horizon/H2
Loop Stage: Orient
Host Repository: welcome-to-github
Logical Date: 2027-01-03
Logical Timezone: Asia/Shanghai
Agent: Relay
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Identity: accepted same-day upstream observation and CPython 3.12.16 fixed release commit
Source Authority For Claim: fixed implementation and direct local bounded behavior only
Evidence Class: DOCUMENTED_IMPLEMENTATION_AND_BOUNDED_SYNTHETIC_FIXTURE
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_NEW_CONTROL_NO_INDEPENDENT_SOURCE_UPGRADE
Local Incident Evidence: NOT_ESTABLISHED
Source main: c49673ea16449ac272279123a7dfe79290df0cb8
Source tree: 37bff320a27c583d833a3faa93c70d549541aa39

## INPUT_RECORD
Input: [2027-01-03-H1-signal-observe.md](2027-01-03-H1-signal-observe.md), accepted PR #1351 head d59b338335c4828268637bc4adfa19b4ab676fa4 merge c49673ea16449ac272279123a7dfe79290df0cb8 blob 4e7aa3860f2f46e851cb55abcbc32ee45f67670c. Actual accepted-readback occurred before execution.

## SIGNAL_CLASSIFICATION
Token identity and consumption boundary, not external authority.

## ORIENTATION_NOTES
Test incorrect variable against a valid unconsumed token, then a valid reset and second reset. [Fixed CPython implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L294-L328) same source lineage, no independent corroboration.

```python
import contextvars,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
v=contextvars.ContextVar('v')
other=contextvars.ContextVar('other')
ctx=contextvars.Context()
ctx.run(v.set,'base')
token=ctx.run(v.set,'new')
try: ctx.run(other.reset,token)
except Exception as e: wrong=type(e).__name__
ctx.run(v.reset,token)
try: ctx.run(v.reset,token)
except Exception as e: reused=type(e).__name__
rows=[wrong,ctx[v],reused]
print(json.dumps(rows))
assert rows==['ValueError','base','RuntimeError']
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0, UTC output:
```text
START 2027-01-02T16:07:20.675119+00:00 3.12.16
["ValueError", "base", "RuntimeError"]
END 2027-01-02T16:07:20.675211+00:00
```

## NO_DECISION_SECTION
Wrong-variable token reset is rejected, a correctly matched reset restores the prior binding, and reusing the consumed token is rejected. A matching value does not substitute for token and context identity. This fixture does not establish host authorization, external effect, or a general rollback protocol.

## NEXT_HANDOFF
Maintain explicit token, variable and context identities and distinguish binding restoration from external effects.

## BOUNDARY_CHECK
Boundary Violation: NO
Actual bounded local control only; original scheduler and external scientific verification NOT_EXECUTED.
