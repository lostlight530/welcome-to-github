# H1 — 2026-12-10 / Invocation marker, scoped identity and effect evidence

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-10
Logical Timezone: Asia/Shanghai
Execution Date: 2026-12-10
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 8330ac8c5ba585174fbbc1efc29e054ffefd6f25
Run Identity: welcome-to-github/H1/20261210/scoped-approval-effect
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Source Identity: OpenAI 2cfb142f / 0b61afb8
Source Authority For Claim: PINNED_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SOURCE_REVIEW_ONLY / UPSTREAM_TESTS_NOT_EXECUTED
Host Applicability: NO_HOST_ADOPTION_ESTABLISHED
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: NEW_PINNED_SOURCE_PREDICATES / NO_RUNTIME_PROMOTION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Original Independent A1 #1153 merged and exact output reread from main before this authoring. Native research and Independent review remain different task identities.

## EXTERNAL_SOURCE_RECORDS
Source ID: OA-2CFB142F / OA-0B61AFB8
URL: fixed commit links below
Evidence Tier: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Confidence: bounded source predicates, no production rate estimate
- [Pending-approval inspection](https://github.com/openai/openai-agents-python/commit/2cfb142f25edf88acab0ed29d6d08ec1b102cff7), OpenAI, committed 2026-12-09T22:21:14Z = Dec10 06:21:14 Asia/Shanghai
- [Conflicting invocation trace errors](https://github.com/openai/openai-agents-python/commit/0b61afb89e726bc9d9e45b6a4d6299d4020a9b6e), OpenAI, committed 2026-12-09T22:28:34Z = Dec10 06:28:34 Asia/Shanghai
Both were read on Dec10 at fixed commit identities. Source/test inspection only; upstream tests and installed SDK NOT_EXECUTED. One publisher lineage, not independent corroboration.

## RAW_SIGNAL_LOG
1. The approval observer identifies an executed-but-not-completed invocation only within the current pending approval and matching invocation identity.
2. The executed marker can precede hooks or input guardrails. It does not prove that the body ran, that an external operation succeeded, or that no effect occurred.
3. Nested ownership returns the enclosing call ID for this state, not a globally unique leaf ID. Ambiguous or stale pending items raise an error rather than returning an ordinary unblocked result.
4. A returned None is not permission or completion. The observer is read-only; approving, rejecting, resolving or executing requires a separate action.
5. Conflicting tool IDs can mark a turn span while preserving an existing error. Trace attachment failure must not replace the invocation-validation error.
6. Source tests distinguish a conflict before any body and reuse after a completed first call; the same later error does not determine prior effects.

## FAILURE_AND_COUNTEREVIDENCE
Horizon signal scope: the observer refines what can be inferred about a pending invocation; the tracing change refines what error survives a conflict. They are distinct source observations from one release lineage, not two independent demonstrations of reliable recovery

External Risk: treating an internal execution marker or trace error as an authoritative receiver receipt.
External Evidence: the pinned source objects, not a measured vendor runtime.
Local Incident: NOT_ESTABLISHED.
Existing Defense: NOT_MEASURED.
Measured Effectiveness: NOT_COMPUTED.
Uncertainty: current installed build, owner uniqueness, real receiver outcome and actual effect-time authorization remain unverified.

## EVIDENCE_DELTA
NEW_EVIDENCE: a read-only pending-approval observer and conflict-to-turn-span handling with explicit identity/error preservation.
CORRECTED_INTERPRETATION: executed marker, tool-body entry, committed output, receiver effect, current permission and terminal completion are separate predicates.
NEW_COUNTEREVIDENCE: a hook can fail after marking execution but before body entry; a conflict can arise after an earlier completed call.
UNCHANGED_BOUNDARY: no vendor SDK, provider, host deployment or authoritative external effect service executed.
UNKNOWN_RETAINED: installed behavior, external effects, fresh permission and independent semantic adjudication.
NEXT_RETEST_CONDITION: exact SDK build, named pending item/owner and receiver-side effect receipt across interruption and restore.

## NEXT_HANDOFF
This original H1 must be merged and freshly read before its same-day orientation. W50 and December OPEN; D10 remains separate.

## BOUNDARY_CHECK
Only today's new research and necessary current navigation. No historical Jules producer, archive, host runtime, frontend, dependency, workflow or permissions changed.
