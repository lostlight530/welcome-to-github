# H1 — 2026-12-09 / Run-local rejection and cross-run exposure

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-09
Logical Timezone: Asia/Shanghai
Execution Date: 2026-12-09
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 90ae4a799a872c6880d639805a646d72536922ce
Run Identity: welcome-to-github/H1/20261209/session-carry-and-cancel-witness
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Source Identity: OpenAI 63cb1674 / 03854919
Source Authority For Claim: PINNED_DOCUMENTATION_IMPLEMENTATION_AND_TEST_SOURCE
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
Original Independent A1 #1147 merged at 90ae4a799a872c6880d639805a646d72536922ce and exact accepted body freshly read from main.
It is not this Native producer. Dec08 ordering/callback research remains its original observation.

## EXTERNAL_SOURCE_RECORDS
Source ID: OA-63CB1674 / OA-03854919
URL: fixed commit links below
Evidence Tier: PRIMARY_DOCUMENTATION_AND_IMPLEMENTATION_SOURCE
Confidence: exact source predicates, no installed-runtime confidence estimate
- [Guardrail/session documentation](https://github.com/openai/openai-agents-python/commit/63cb1674d7f20bd46ee0696aad2789e3ccbda569), committed 2026-12-08T21:26:46Z = Dec09 05:26:46 Asia/Shanghai; documentation change, not a new runtime repair
- [Cancellation-span implementation and test source](https://github.com/openai/openai-agents-python/commit/03854919995f8acc283c0ea5c13d0083506b74cf), committed 2026-12-08T21:27:07Z = Dec09 05:27:07 Asia/Shanghai; source inspected, upstream tests NOT_EXECUTED
Both are one OpenAI publisher lineage, not independent corroboration or proof of an installed host build.

## RAW_SIGNAL_LOG
1. The documentation distinguishes this run's rejection from the lifetime of stored input. Default session history can retain input that was rejected before a model call.
2. The stated boundary covers parallel/blocking and streamed/non-streamed paths. It does not assert that every later execution necessarily consumes that history.
3. Application-side admission before invoking the runner is a different control point from the runner's guardrail verdict.
4. The cancellation change marks selected function-tool spans while preserving an earlier error and re-raising cancellation. A cancelled span is not an authoritative effect-sink receipt.
5. The cancellation helper suppresses tracing failures so tracing does not replace the propagated cancellation; telemetry completeness and control flow remain distinct.
6. Source tests cover function/custom and streamed/non-streamed combinations. Their existence is not our execution of those tests or proof of every tool/process outcome.

## FAILURE_AND_COUNTEREVIDENCE
External Risk: treating run-local prevention as cross-run data exclusion, or cancellation telemetry as proof that no earlier side effect committed.
Local Incident: NOT_ESTABLISHED.
Existing Defense: NOT_MEASURED.
Measured Effectiveness: NOT_COMPUTED.
The explicit later-run exposure is counterevidence to a universal no-model-exposure inference. No host incident is inferred from that external possibility.

## EVIDENCE_DELTA
NEW_EVIDENCE: Dec09 Shanghai pinned source changes, including an explicitly cross-run storage boundary.
CORRECTED_INTERPRETATION: rejected-now, stored-history, consumed-later, cancelled-span and committed-effect have separate identities.
NEW_COUNTEREVIDENCE: cancellation can propagate after an effect; preserved earlier errors mean a single error label is not a complete event history.
UNCHANGED_BOUNDARY: no upstream SDK, provider, deployed system, real policy authority or effect sink executed.
UNKNOWN_RETAINED: installed version, application admission policy, future history consumer and effect reconciliation.
NEXT_RETEST_CONDITION: exact build with named session history, rejection, next invocation input and authoritative sink evidence.

## NEXT_HANDOFF
Same-day original H1 must merge and be fresh-read before H2.
W50 and December OPEN. No H3/A3, monthly seal, D7 or independent reproduction credit.

## BOUNDARY_CHECK
Only new dated research and separately identified Web records. Existing Jules history and host code, archive, frontend, dependencies, credentials, permissions and workflows unchanged.
