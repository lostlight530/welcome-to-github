# H1 — 2027-01-03 / Reset token identity is bound to its original context

## CORTEX_RUN_HEADER
Task ID: H1
Canonical Identity: welcome/horizon/H1
Loop Stage: Observe
Host Repository: welcome-to-github
Logical Date: 2027-01-03
Logical Timezone: Asia/Shanghai
Agent: Relay
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_LOCAL_OBSERVATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Status: VERIFIED_SOURCE_SCOPE
Evidence Class: DOCUMENTED_SEMANTICS_AND_BOUNDED_LOCAL_FIXTURE
Source Identity: CPython 3.12.16 fixed release commit and local 3.12.16 runtime
Source Authority For Claim: PRIMARY_LIBRARY_IMPLEMENTATION_FOR_SCOPE_ONLY
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: NEW_BOUNDED_LIBRARY_CONTROL_NOT_INDEPENDENT_SOURCE_UPGRADE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 8897cefc65a911ad9f9440bc6df8cf84d3bc9457
Repository Baseline Read: 2027-01-02T16:02Z (fixed main acquisition began around this minute)
Environment: CPython 3.12.16

## INPUT_RECORD
[Prior-day observation](2027-01-02-H1-signal-observe.md) and [policy](EVIDENCE_POLICY.md), prior evidence not independent corroboration.

## EXTERNAL_SOURCE_RECORDS
Source ID: CPYTHON-3.12.16-2c2462af
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L294-L328
Evidence Tier: PRIMARY_DOCUMENTATION_OR_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Uncertainty: synthetic process only
Local Evidence Available: YES_BOUNDED_SYNTHETIC_FIXTURE_ONLY
Source retrieved on January 3 Shanghai before execution.

Token reset checks the identity of the original context and variable independently of value equality. A copied context shares the current binding but cannot consume the original context's reset token. The invalid reset leaves both bindings unchanged; the token still works in the original context.

## RAW_SIGNAL_LOG

Falsifiable hypothesis: a copied equal-valued context can reset a token created in the original.

```python
import contextvars,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
v=contextvars.ContextVar('v')
ctx=contextvars.Context()
ctx.run(v.set,'base')
token=ctx.run(v.set,'new')
copy=ctx.copy()
try: copy.run(v.reset,token)
except Exception as e: wrong=type(e).__name__
before=[ctx[v],copy[v],wrong]
ctx.run(v.reset,token)
rows=[before,[ctx[v],copy[v]]]
print(json.dumps(rows))
assert rows==[['new','new','ValueError'],['base','new']]
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0, original stdout UTC:
```text
START 2027-01-02T16:03:35.084879+00:00 3.12.16
[["new", "new", "ValueError"], ["base", "new"]]
END 2027-01-02T16:03:35.084990+00:00
```

## BOUNDARY_CHECK
Boundary Violation: NO
Token reset checks the identity of the original context and variable independently of value equality. A copied context shares the current binding but cannot consume the original context's reset token. The invalid reset leaves both bindings unchanged; the token still works in the original context. Fixture-level observation only; no external effect, host capability, independent verification, native schedule execution or natural-period closure.

## NEXT_HANDOFF
After accepted same-day main readback, independently test token reuse after successful reset.
