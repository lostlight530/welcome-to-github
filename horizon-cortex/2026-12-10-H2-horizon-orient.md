# H2 — 2026-12-10 / Invocation marker, scoped identity and effect evidence

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H2
Canonical Identity: welcome/horizon/H2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-10
Logical Timezone: Asia/Shanghai
Execution Date: 2026-12-10
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 3cdef25f739b2ca18eb4d5b165636813cb52d4f2
Run Identity: welcome-to-github/H2/20261210/scoped-approval-effect
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Source Identity: OpenAI 2cfb142f / 0b61afb8
Source Authority For Claim: PINNED_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SOURCE_REVIEW_ONLY / UPSTREAM_TESTS_NOT_EXECUTED
Host Applicability: NO_HOST_ADOPTION_ESTABLISHED
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: ORIGINAL_UPSTREAM_MERGE_READBACK_AND_COUNTEREVIDENCE / NO_RUNTIME_PROMOTION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Same-day source record: [2026-12-10-H1-signal-observe.md](2026-12-10-H1-signal-observe.md)
Same-day original H1: PR #1154; head `68cde7605b21c394d6f25d0f8f5ed4fc3a550a98`; merge `3cdef25f739b2ca18eb4d5b165636813cb52d4f2`.
Exact original upstream artifact was read back from main after merge. This orientation is not Independent A2, Parallax/Ballast production, or independent publisher corroboration.

## EXTERNAL_SOURCE_RECORDS

Source ID: OA-2CFB142F / OA-0B61AFB8
URL: fixed commit links below
Evidence Tier: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Confidence: bounded source predicates, no production rate estimate
- [Pending-approval inspection](https://github.com/openai/openai-agents-python/commit/2cfb142f25edf88acab0ed29d6d08ec1b102cff7), OpenAI, committed 2026-12-09T22:21:14Z = Dec10 06:21:14 Asia/Shanghai
- [Conflicting invocation trace errors](https://github.com/openai/openai-agents-python/commit/0b61afb89e726bc9d9e45b6a4d6299d4020a9b6e), OpenAI, committed 2026-12-09T22:28:34Z = Dec10 06:28:34 Asia/Shanghai
Both were read on Dec10 at fixed commit identities. Source/test inspection only; upstream tests and installed SDK NOT_EXECUTED. One publisher lineage, not independent corroboration.


## SIGNAL_CLASSIFICATION
Approval inspection is read-only observation of a pending invocation state. Conflict tracing concerns a turn-span witness. Neither is authorization, receiver adjudication or a completion protocol.

## ORIENTATION_NOTES
1. Treat executed=true and completed=false as a recovery question, not an instruction to retry. The marker can precede body entry or follow an earlier effect whose output is absent.
2. Resolve the current pending owner, enclosing invocation and payload fingerprint. Equal leaf IDs in two nested owners do not establish one invocation.
3. None from the observer means no blocked marker for that current item, not that approval is safe or the task will finish. Stale/ambiguous items are separate error states.
4. A source test asserting zero calls for same-response conflict does not imply zero earlier effects for cross-turn reuse. Preserve the temporal scope of each test predicate.
5. Existing span errors and tracing failures cannot replace the original validation error. Missing cancellation/conflict telemetry is not proof of absence.
6. For a real effect, obtain current authority and a receiver-bound occurrence/completion receipt separately. Do not upgrade control-state or telemetry into either receipt.

## Bounded counterevidence actually observed
The dated local authored controls at 2026-12-10T02:33:42.870032+00:00 read separate reopened SQLite connections: hook_failed and effect_committed share marker=true/output=false but have effect counts 0 and 1. Two scoped ownership rows share leaf same and differ in owner/blocked state.
Both Web records refer to the same authored control family; this source-based orientation adds no independent experiment, publisher or production observation.

## NO_DECISION_SECTION
NO_HOST_PROMOTION. External Evidence: fixed implementation/test source only.
Local Observation: authored SQLite/key controls, not installed SDK behavior.
Host Applicability: NO_HOST_ADOPTION_ESTABLISHED.
Remaining Uncertainty: actual installed build, current authorization, live owner graph and authoritative receiver outcome.
External Risk: over-extending marker and trace witnesses.
Local Incident: NOT_ESTABLISHED.
Existing Defense: NOT_MEASURED.
Measured Effectiveness: NOT_COMPUTED.

## EVIDENCE_DELTA
NEW_EVIDENCE: actual original upstream merge/readback plus a receiver-state counterexample to the weak marker inference.
CORRECTED_INTERPRETATION: pending state, body entry, scope uniqueness, committed output and effect receipt are different dimensions.
NEW_COUNTEREVIDENCE: equal weak marker with unequal receiver state; equal leaf IDs with unequal owners.
UNCHANGED_BOUNDARY: no vendor SDK, cloud service, real permission authority or independent semantic adjudication executed.
UNKNOWN_RETAINED: deployed behavior and real effect reconciliation.
NEXT_RETEST_CONDITION: fixed SDK build and current pending item, interruption before/after authoritative receiver commit, restore and current-authorization check.

## NEXT_HANDOFF
Independent A2 may review the current Dec01–10 AS_OF relationship state after this acceptance. D10 is separate. W50 and December remain OPEN, not period FINAL.

## BOUNDARY_CHECK
Only this new dated orientation. Original Jules history, host code, archive, frontend, dependencies, workflows and permissions unchanged.
