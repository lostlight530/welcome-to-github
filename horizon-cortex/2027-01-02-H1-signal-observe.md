# H1 — 2027-01-02 / Copied context identity versus mutable referent

## CORTEX_RUN_HEADER
Task ID: H1
Canonical Identity: welcome/horizon/H1
Loop Stage: Observe
Host Repository: welcome-to-github
Logical Date: 2027-01-02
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
Source main: 0eaf2bd6e0c212cb913be5cab072cbb070cd4767
Source tree: 13dd854e4548d2fe1b1287797a5ef0d5b00fd9d0
Repository Baseline Read: 2027-01-02T09:21:56.299Z
Environment: CPython 3.12.16

## INPUT_RECORD
[January 1 upstream](2027-01-01-H1-signal-observe.md) and [orientation](2027-01-01-H2-horizon-orient.md) preserve their own observations. Today's control tests a different boundary; the prior result is context, not independent corroboration.
[Current evidence policy](EVIDENCE_POLICY.md).

## EXTERNAL_SOURCE_RECORDS
Source ID: CPYTHON-CONTEXT-2c2462af
URL: https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c
Blob: `e5899219daac8c934bbb6c328885ea158cbd8cc7`
Source: [fixed implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L638-L649)
Evidence Tier: PRIMARY_IMPLEMENTATION
External Evidence: FIXED_SOURCE_READ
Confidence: VERIFIED_FOR_BOUNDED_LIBRARY_SEMANTICS_ONLY
Uncertainty: synthetic local process only; no host or external effect verification
Local Evidence Available: YES_BOUNDED_SYNTHETIC_FIXTURE_ONLY
Documentation: [fixed public documentation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Doc/library/contextvars.rst#L193-L200), blob `2a79dfe8f81e26eb5a47599c25902fc7f5354b3a`; same publisher, not an independent source.
Source publication identity: [CPython 3.12.16 commit](https://github.com/python/cpython/commit/2c2462afc5d978d31f3d073001fc202d269917ff), recorded commit time 2026-10-25T18:24:37Z. Fixed implementation and documentation retrieved on January 2 Shanghai before the control start.

Context.copy creates a separate context object using the existing mapping representation, while the public documentation specifies shallow copy. Separate mapping identity does not guarantee distinct mutable values.

## RAW_SIGNAL_LOG

Falsifiable hypothesis: if a distinct context guarantees isolation of stored mutable state, mutation through the copied context cannot appear in the original.

```python
import contextvars,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
v=contextvars.ContextVar('payload')
original=contextvars.Context()
original.run(v.set,['initial'])
copied=original.copy()
before=[original is copied,original[v] is copied[v],list(original[v]),list(copied[v])]
copied.run(lambda: v.get().append('via-copy'))
after=[original[v] is copied[v],list(original[v]),list(copied[v])]
rows=[before,after]
print(json.dumps(rows,separators=(',',':')))
assert rows==[[False,True,['initial'],['initial']],[True,['initial','via-copy'],['initial','via-copy']]]
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output (UTC):
```text
START 2027-01-02T09:21:39.370090+00:00 3.12.16
[[false,true,["initial"],["initial"]],[true,["initial","via-copy"],["initial","via-copy"]]]
END 2027-01-02T09:21:39.370238+00:00
```

## BOUNDARY_CHECK
Boundary Violation: NO
The contexts are distinct, but their stored list references are identical. Mutating the referent through the copy changes the value observed in both contexts. No context persistence, deep isolation, host authorization or external effect is established.
No host production control, external effect, original native scheduler execution, whole-day/period closure or independent scientific acceptance is claimed.

## NEXT_HANDOFF
After accepted same-day H1 main readback, compare rebinding versus in-place mutation and record the precise identity boundary.
