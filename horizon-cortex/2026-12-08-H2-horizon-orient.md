# H2 — 2026-12-08 / Continuation fencing, callback and effect are separate

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H2
Canonical Identity: welcome/horizon/H2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-08
Logical Timezone: Asia/Shanghai
Execution Date: 2026-12-08
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: f928571754430db89dacc5e27ca2941a6137f37c
Run Identity: welcome-to-github/H2/20261208/guardrail-order-and-span-identity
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
Input: [same-day H1](2026-12-08-H1-signal-observe.md).
Original PR #1142, final head 5cb2fc185f45e94340dbcb7649955ab6f205292b, merge f928571754430db89dacc5e27ca2941a6137f37c.
Fresh main f928571754430db89dacc5e27ca2941a6137f37c; exact H1 content read back after merge.
This is Horizon H2, not Independent A2 or Parallax Daily.

## SIGNAL_CLASSIFICATION
- [OpenAI delegated input-guardrail change](https://github.com/openai/openai-agents-python/commit/3803b782ef9be56c9b1d68f42e340b0e8fbb3f7a), 2026-12-07T20:28:59Z / Dec08 Shanghai; pinned implementation and test source, tests inspected not executed here.
- [OpenAI opt-in tool-call tracing](https://github.com/openai/openai-agents-python/commit/82a58166a54666fd5c9db9b0667d82bd40371ef2), 2026-12-07T23:10:57Z / Dec08 Shanghai; same publisher, not independent corroboration.
- [Anthropic SDK 2.18.0 release source](https://github.com/anthropics/anthropic-sdk-python/commit/c7000d81a2ebb2c449b4b46d4aa70718e1ee5df5), 2026-12-07T18:34:26Z; second publisher addressing different propositions, changelog not runtime evidence.
The source tests are inspected, not executed; two OpenAI commits have one publisher.

## ORIENTATION_NOTES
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
12. A local authored event model has reject-after-effect on the ordinary path and reject-without-effect on the delegated gate path. It illustrates distinct predicates, not proof that a real SDK implements exactly that simplified model.

## NO_DECISION_SECTION
NO_HOST_PROMOTION.
External Risk: inferring rollback from continuation rejection or effects from tracing.
Local Incident: NOT_ESTABLISHED.
Existing Defense: NOT_MEASURED.
Measured Effectiveness: NOT_COMPUTED.

## EVIDENCE_DELTA
NEW_EVIDENCE: actual merged same-day H1 input; source-specific ordinary/delegated counterexample.
CORRECTED_INTERPRETATION: a child waiting for its parent is not a general guarantee that every ordinary tool waits before its first effect.
NEW_COUNTEREVIDENCE: callback can precede blocking, repeated call ID can span a resumed attempt.
UNCHANGED_BOUNDARY: no upstream SDK run, live authority or sink receipt.
UNKNOWN_RETAINED: installed version, race windows outside selected paths, real cancellation and completion.
NEXT_RETEST_CONDITION: exact version, ordinary/delegated paths, parent accept/reject and authoritative effect/span identity.

## NEXT_HANDOFF
W50 and December OPEN; retain existing watch identities and no host adoption.
No new weekly settlement, D7 or month-final experiment.

## BOUNDARY_CHECK
Only new dated Horizon orientation; original research histories and host implementation unchanged.
