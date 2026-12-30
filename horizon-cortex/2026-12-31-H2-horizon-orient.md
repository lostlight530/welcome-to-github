# H2 — 2026-12-31 / One-use context reset tokens

## CORTEX_RUN_HEADER
Task ID: H2
Canonical Identity: welcome/horizon/H2
Loop Stage: Orient
Host Repository: welcome-to-github
Logical Date: 2026-12-31
Logical Timezone: Asia/Shanghai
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
Source main: e82da5c4df1eb6d98dbc97d8fb04da82cf2e53a5
Source tree: 08cf020bd2a6d04e14391a6513f21453d19b5d8c

## INPUT_RECORD
Input: [2026-12-31-H1-signal-observe.md](2026-12-31-H1-signal-observe.md)
[Accepted original #1313](https://github.com/lostlight530/welcome-to-github/pull/1313); exact head `cd2f1be54f4389dab3ad0b66a2c8fb8ef95194bc`, merge and readback main `e82da5c4df1eb6d98dbc97d8fb04da82cf2e53a5`, accepted record blob `e3095d35419ce87507be1d868bbe5375a6224aee`, actual readback 2026-12-30T16:24:41.490Z. Downstream control executed only after readback

## SIGNAL_CLASSIFICATION
One-use token runtime semantics; not evidence of host behavior

## ORIENTATION_NOTES
A valid original-context reset consumes the token. The later binding is distinct; a repeated reset must not roll it back.

Source: [fixed CPython implementation](https://github.com/python/cpython/blob/2c2462afc5d978d31f3d073001fc202d269917ff/Python/context.c); inherited same publisher and implementation, not independent source or third-party evaluation

```python
import contextvars,sys,json
from datetime import datetime,timezone
print('START',datetime.now(timezone.utc).isoformat(),sys.version.split()[0])
v=contextvars.ContextVar('v',default='unset')
token=v.set('first');v.reset(token);active=v.get()
v.set('later')
try:v.reset(token)
except RuntimeError: outcome='RuntimeError'
else:outcome='accepted'
rows=[active,outcome,v.get()]
print(json.dumps(rows));assert rows==['unset','RuntimeError','later']
print('END',datetime.now(timezone.utc).isoformat())
```

Actual exit 0; raw output
```text
START 2026-12-30T16:25:01.114006+00:00 3.12.16
["unset", "RuntimeError", "later"]
END 2026-12-30T16:25:01.114655+00:00
```

## NO_DECISION_SECTION
A one-use runtime token is not a general rollback mechanism. The second reset raises RuntimeError and leaves the later binding unchanged.
No host change or real production recommendation, independent experiment or external adoption

## NEXT_HANDOFF
Require actual effect identity and independent state or receipt authority before making a cross-boundary claim

## BOUNDARY_CHECK
Boundary Violation: NO
Local CPython control only. No production task, external effect, authority or scientific acceptance established
