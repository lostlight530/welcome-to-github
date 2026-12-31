# H2 — 2027-01-01 / Reset restores absence versus explicit binding

## CORTEX_RUN_HEADER
Task ID: H2
Canonical Identity: welcome/horizon/H2
Loop Stage: Orient
Host Repository: welcome-to-github
Logical Date: 2027-01-01
Logical Timezone: Asia/Shanghai
Agent: Relay
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Task Status: BOUNDED_ORIENTATION_COMPLETE
Current Path Status: REVIEW_CANDIDATE
Source Identity: accepted same-day upstream observation and CPython 3.12.16
Source Authority For Claim: fixed implementation and direct local bounded behavior only
Evidence Class: DOCUMENTED_IMPLEMENTATION_AND_BOUNDED_SYNTHETIC_FIXTURE
Independent Verification: NOT_EXECUTED_AS_INDEPENDENT_THIRD_PARTY
Host Applicability: RESEARCH_ONLY_NOT_TESTED_ON_HOST
Original Execution Status: BOUNDED_LOCAL_CPYTHON_CONTROL_EXECUTED
Evidence Upgrade Basis: BOUNDED_NEW_CONTROL_NO_INDEPENDENT_SOURCE_UPGRADE
Local Incident Evidence: NOT_ESTABLISHED
Source main: 255d528b341df1da32f8306f2f04f584a53ae4ce
Source tree: 2addac54454f163281f56d8d236d6d1fff168f87

## INPUT_RECORD
Input: [2027-01-01-H1-signal-observe.md](2027-01-01-H1-signal-observe.md)
[Accepted original #1330](https://github.com/lostlight530/welcome-to-github/pull/1330); exact head `cc3b410e1a60b8bcb7fd2e9bf5405785f00c682e`, merge and readback main `255d528b341df1da32f8306f2f04f584a53ae4ce`, accepted record blob `ea556b8a2dc453603854ea04f17aa5b254ef21a9`, actual readback 2026-12-31T16:24:03.123Z. The downstream control was executed after this readback

## SIGNAL_CLASSIFICATION
Context membership and reset-token old value, not host behavior or external authority

## ORIENTATION_NOTES

H1 showed two effective ready values with different stored-member states. Test whether reset after setting busy restores merely the effective value or also the prior explicit presence state

Source: [fixed CPython reset implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L294-L332) and [Token.old_value implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c#L1174-L1182); source blob `e5899219daac8c934bbb6c328885ea158cbd8cc7`, read again after upstream acceptance; inherited same publisher and implementation, not independent corroboration

```python
import contextvars,json,sys
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
v=contextvars.ContextVar('status',default='ready')
def test(label):
    before=contextvars.copy_context()
    token=v.set('busy')
    missing=token.old_value is contextvars.Token.MISSING
    old='MISSING' if missing else token.old_value
    v.reset(token)
    restored=contextvars.copy_context()
    return [label,v.get(),v in before,missing,old,v in restored,restored.get(v,'absent')]
rows=[]
for label in ('absent','explicit'):
    ctx=contextvars.Context()
    if label=='explicit':
        ctx.run(v.set,'ready')
    rows.append(ctx.run(test,label))
print(json.dumps(rows,separators=(',',':')))
assert rows==[['absent','ready',False,True,'MISSING',False,'absent'],['explicit','ready',True,False,'ready',True,'ready']]
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output
```text
START 2026-12-31T16:24:21.788900+00:00 3.12.16
[["absent","ready",false,true,"MISSING",false,"absent"],["explicit","ready",true,false,"ready",true,"ready"]]
END 2026-12-31T16:24:21.789051+00:00
```

## NO_DECISION_SECTION
Both contexts restored the effective ready value. The originally absent context had Token.MISSING and reset removed the binding; the explicit default context retained its original binding. A check of only the effective fallback cannot prove the previous presence state was restored

This is context-library semantics, not a host architectural change, user authorization change, independent external evidence or production guidance

## NEXT_HANDOFF
A context restoration claim should identify the tracked value, prior membership and applicable token identity; a real cross-tool effect still requires separately identified evidence and authority

## BOUNDARY_CHECK
Boundary Violation: NO
Actual local CPython control only, no external effect, host production, scheduler execution, whole-day/period closure or independent scientific acceptance
