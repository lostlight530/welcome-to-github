# H2 — 2026-12-09 / Run-local rejection and cross-run exposure

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H2
Canonical Identity: welcome/horizon/H2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-09
Logical Timezone: Asia/Shanghai
Execution Date: 2026-12-09
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 7656cf4c96188fbfbb417a8593533c222ef1bd48
Run Identity: welcome-to-github/H2/20261209/session-carry-and-cancel-witness
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Source Identity: OpenAI 63cb1674 / 03854919
Source Authority For Claim: PINNED_DOCUMENTATION_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SOURCE_REVIEW_ONLY / UPSTREAM_TESTS_NOT_EXECUTED
Host Applicability: NO_HOST_ADOPTION_ESTABLISHED
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: ORIGINAL_UPSTREAM_MERGE_READBACK_AND_ATTRIBUTED_COUNTERMODEL / NO_RUNTIME_PROMOTION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Input: [same-day original H1](2026-12-09-H1-signal-observe.md).
Original upstream PR #1148; final head `7033af767eb8c820be5f8528715c826d84abe3f1`; merge `7656cf4c96188fbfbb417a8593533c222ef1bd48`.
Fresh main `7656cf4c96188fbfbb417a8593533c222ef1bd48`; exact upstream body and blob read after actual merge, before this orientation.
This is Horizon H2, not Independent A2 or the separate Web producer.

## SIGNAL_CLASSIFICATION
- [Session-history clarification](https://github.com/openai/openai-agents-python/commit/63cb1674d7f20bd46ee0696aad2789e3ccbda569): pinned documentation, committed Dec09 Shanghai; no new SDK repair or installed behavior measured.
- [Cancellation-span change](https://github.com/openai/openai-agents-python/commit/03854919995f8acc283c0ea5c13d0083506b74cf): pinned implementation/test source; upstream tests not executed here.
Source ID: OA-63CB1674 / OA-03854919
One OpenAI publisher lineage. Source rereading and H1 inheritance are not independent corroboration.

## ORIENTATION_NOTES
1. The strongest safe interpretation of blocking input rejection is scoped to this invocation's model/tool entry, not every future history consumer.
2. A complete evidence tuple must include the rejected item, history admission rule, session identity, consuming invocation and actual input sent to that invocation.
3. Application pre-admission and runner guardrails sit at different control points. A correct guardrail does not establish that the application had an appropriate data-retention policy.
4. Cancellation propagation, a retained earlier error, callback delivery, child process termination and receiver-side committed effects are separate observations.
5. An earlier span error can remain intact while cancellation is re-raised; absence of a new cancellation label is not proof that no cancellation occurred.
6. Conversely, a cancellation label is not proof that a process, remote tool or prior effect ceased. Obtain authoritative object-specific terminal/effect evidence before claiming completion.

## Bounded countermodel actually observed
One authored invocation at 2026-12-09T01:01:07.257561+00:00, Python 3.12.16, produced four session-admission and four cancel/effect controls.
The [same-day Parallax record](../parallax/records/2026-12/2026-12-09.md) contains the actual table; it is not an upstream SDK run or independent evaluator.
| Weak witness | Counterexample in the authored model | Remaining runtime question |
| --- | --- | --- |
| First run rejected before model entry | Stored item remains available to the modeled next invocation | Does the named deployed session actually admit and reuse it? |
| Cancellation propagated | Prior effect count can be zero or one | Did the authoritative receiver commit, roll back or compensate? |
| Earlier span error preserved | Cancellation still propagates | Is the telemetry stream complete and tied to the exact attempt? |
Two named Web outputs share one actual execution window; this orientation adds no new independent experiment.

## NO_DECISION_SECTION
NO_HOST_PROMOTION.
External Evidence: the exact source objects above, not a measured production outcome.
Local Observation: authored finite controls only; no host incident inferred.
Host Applicability: NO_HOST_ADOPTION_ESTABLISHED.
Remaining Uncertainty: installed build, live authority, session policy, external receiver state and end-to-end completion.
External Risk: over-extending invocation-local or telemetry-local witnesses.
Local Incident: NOT_ESTABLISHED.
Existing Defense: NOT_MEASURED.
Measured Effectiveness: NOT_COMPUTED.

## EVIDENCE_DELTA
NEW_EVIDENCE: actual upstream merge/readback and explicitly attributed finite countermodel observations.
CORRECTED_INTERPRETATION: proof scope includes invocation and consumer, not just a rejection or span label.
NEW_COUNTEREVIDENCE: rejected first call with retained history, and cancelled paths with different prior-effect state.
UNCHANGED_BOUNDARY: source-level vendor predicates and authored controls do not establish an installed system's behavior.
UNKNOWN_RETAINED: deployed version, future history reuse, policy completeness and authoritative effect reconciliation.
NEXT_RETEST_CONDITION: exact SDK/build, named session, two invocations and receiver-side traces, with current authorization independently evidenced.

## NEXT_HANDOFF
W50 and December remain OPEN. Retain historical H1/A1 and old failures. No H3/A3, Monthly FINAL or D audit credit.
Independent A2 may now examine the full Dec01–09 state including this accepted orientation; it cannot promote these controls to scientific reproduction.

## BOUNDARY_CHECK
Only this new dated orientation artifact. No host code, original Jules execution, archive, frontend, workflow, dependency, credential or permission change.
