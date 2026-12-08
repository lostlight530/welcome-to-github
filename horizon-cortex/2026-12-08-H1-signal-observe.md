# H1 — 2026-12-08 / Guardrail verdict ordering is not effect rollback

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-08
Logical Timezone: Asia/Shanghai
Execution Date: 2026-12-08
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 2a9e47d097ca49a3affc2482585cfc267cd21aa3
Run Identity: welcome-to-github/H1/20261208/guardrail-order-and-span-identity
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Source Identity: OpenAI 3803b782 + 82a58166; Anthropic c7000d81
Source Authority For Claim: PINNED_IMPLEMENTATION_TEST_AND_RELEASE_SOURCE
Independent Verification: SOURCE_REVIEW_ONLY / UPSTREAM_TESTS_NOT_EXECUTED
Host Applicability: NO_HOST_ADOPTION_ESTABLISHED
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: NEW_PINNED_PATCHES / NO_RUNTIME_PROMOTION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
The original Independent A1 has merged and been freshly read, but is not this Native producer.
Yesterday's scoped membership and effect/history separation remain inherited questions.
Today inspects newly published guardrail ordering and trace identity changes, not a renamed batch-membership study.

## EXTERNAL_SOURCE_RECORDS
Source ID: OA-3803B782 / OA-82A58166 / AN-C7000D81
URL: fixed commits below
Evidence Tier: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Confidence: source predicates bounded; installed behavior UNVERIFIED
- [OpenAI delegated input-guardrail change](https://github.com/openai/openai-agents-python/commit/3803b782ef9be56c9b1d68f42e340b0e8fbb3f7a), 2026-12-07T20:28:59Z / Dec08 Shanghai; pinned implementation and test source, tests inspected not executed here.
- [OpenAI opt-in tool-call tracing](https://github.com/openai/openai-agents-python/commit/82a58166a54666fd5c9db9b0667d82bd40371ef2), 2026-12-07T23:10:57Z / Dec08 Shanghai; same publisher, not independent corroboration.
- [Anthropic SDK 2.18.0 release source](https://github.com/anthropics/anthropic-sdk-python/commit/c7000d81a2ebb2c449b4b46d4aa70718e1ee5df5), 2026-12-07T18:34:26Z; second publisher addressing different propositions, changelog not runtime evidence.

## RAW_SIGNAL_LOG
1. Delegated agent-as-tool runs capture a parent guardrail gate; child model/tool turns wait for its tracked task before starting.
2. Parent-task cancellation remains parent-owned through asyncio.shield; this is not a distributed cancellation or external effect rollback guarantee.
3. Validator agents invoked from an input check use a reset gate scope so that they do not wait for the verdict they themselves must compute.
4. The streamed run-loop change waits before a continuing speculative turn and preserves executed call/output records on rejected non-resumable state.
5. The inspected streamed regression deliberately executes its first ordinary tool before releasing the parallel input guardrail. Rejection prevents continuation; it does not retroactively prevent that first effect.
6. The delegated regression checks child model/tool inactivity while the parent verdict is pending, in streaming and non-streaming combinations; this is an asserted source test, not our upstream run.
7. The tracing callback opts in by processor override; an ordinary processor receives no added shared-span call-ID field or export.
8. A callback can be delivered for a call later blocked by a guardrail or approval. A new span after approval can reuse the same call ID; correlation is not effect occurrence or uniqueness.
9. The callback treats call IDs as untrusted and potentially sensitive even when trace_include_sensitive_data=False. Do not copy example values into unrestricted logs.
10. The Anthropic release notes distinguish dropped-connection API errors from errors raised by caller code, and mark sensitive repr values separately from direct attribute access.
11. Release existence does not establish that any host installed that version or measured safety, latency, memory durability or adoption.

## FAILURE_AND_COUNTEREVIDENCE
External Risk: confusing a rejected continuation with prevention of an already executed speculative effect.
Local Incident: NOT_ESTABLISHED.
Existing Defense: NOT_MEASURED.
Measured Effectiveness: NOT_COMPUTED.
A delegated child's guarded model start and an ordinary speculative tool are different execution paths; do not apply the stronger path's result to both.
Callback receipt is not execution receipt. Guardrail execution integrity does not prove policy completeness or semantic safety.

## EVIDENCE_DELTA
NEW_EVIDENCE: new pinned control-flow and callback/test predicates, published Dec08 Shanghai.
CORRECTED_INTERPRETATION: parent verdict, child model start, first speculative effect, callback and continuation are distinct events.
NEW_COUNTEREVIDENCE: first ordinary tool can execute before the final reject; blocked calls can still have callbacks.
UNCHANGED_BOUNDARY: no installed SDK/provider run, host adoption or local incident.
UNKNOWN_RETAINED: live effect sink, cancellation across services, verifier independence and deployed version.
NEXT_RETEST_CONDITION: pinned runtime, parent reject/accept, child delegation/ordinary tool, timing trace and authoritative sink receipts.

## NEXT_HANDOFF
Original H1 merge and fresh-main artifact read required before H2.
W50 and December OPEN; no new H3/A3 or month-close credit.

## BOUNDARY_CHECK
Only this research artifact; no host code, archive, frontend, dependency, permissions or workflow changes.
