# H2 — 2027-01-02 / Rebinding isolates a mapping entry; reset restores the shared referent

## CORTEX_RUN_HEADER
Task ID: H2
Canonical Identity: welcome/horizon/H2
Loop Stage: Orient
Host Repository: welcome-to-github
Logical Date: 2027-01-02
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
Source main: d2209bf2ec400fb3c0741cec77c289f225577302
Source tree: 5f8f4e45ae845b3f964c6d5c17fa53ba0cc62353

## INPUT_RECORD
Input: [2027-01-02-H1-signal-observe.md](2027-01-02-H1-signal-observe.md)
[Accepted original #1348](https://github.com/lostlight530/welcome-to-github/pull/1348); head `3a8e7cef1aeb3a1a4d6cba270086749369e6b5c5`, merged and read-back main `d2209bf2ec400fb3c0741cec77c289f225577302`, accepted record blob `77263e6928d66d7213999355a80f038392a15620`, actual readback 2027-01-02T09:25:29.475Z. This separate downstream control was executed after accepted upstream readback.

## SIGNAL_CLASSIFICATION
Context mapping replacement and token restoration, not deep-copy isolation or authority.

## ORIENTATION_NOTES

H1 established the distinct context and shared list. Rebind the variable in the copy to a different list, mutate that new list, reset using the token in the same context, then mutate the restored reference. This separates mapping replacement from mutation of the referenced object.

Source: [fixed mapping update](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L732-L754) and [fixed token reset](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L294-L328); fixed CPython implementation blob `e5899219daac8c934bbb6c328885ea158cbd8cc7`; read again after upstream acceptance, inherited source lineage, no independent corroboration.

```python
import contextvars,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
v=contextvars.ContextVar('payload')
original=contextvars.Context()
original.run(v.set,['initial'])
copied=original.copy()
token=copied.run(v.set,['replacement'])
copied.run(lambda: v.get().append('new-copy-only'))
rows=[[original[v] is copied[v],list(original[v]),list(copied[v])]]
copied.run(v.reset,token)
rows.append([original[v] is copied[v],list(original[v]),list(copied[v])])
copied.run(lambda: v.get().append('shared-again'))
rows.append([original[v] is copied[v],list(original[v]),list(copied[v])])
print(json.dumps(rows,separators=(',',':')))
assert rows==[[False,['initial'],['replacement','new-copy-only']],[True,['initial'],['initial']],[True,['initial','shared-again'],['initial','shared-again']]]
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output (UTC):
```text
START 2027-01-02T09:25:30.729495+00:00 3.12.16
[[false,["initial"],["replacement","new-copy-only"]],[true,["initial"],["initial"]],[true,["initial","shared-again"],["initial","shared-again"]]]
END 2027-01-02T09:25:30.729648+00:00
```

## NO_DECISION_SECTION
The replacement list was local to the copied context, and its mutation did not affect the original. Reset restored the prior shared list identity, and a later mutation of that referent became visible in both contexts. Mapping isolation and referent isolation are distinct observations. Rollback of a binding cannot be taken as rollback of all referent mutations, let alone external side effects. No host architectural or authorization recommendation follows.

## NEXT_HANDOFF
Future context isolation claims should name both the mapping identity and referent semantics; state rollback claims need a separate target and effect receipt.

## BOUNDARY_CHECK
Boundary Violation: NO
Actual bounded local control only. No native scheduler execution, host production, external side effects, whole-day/period closure or independent scientific acceptance.
