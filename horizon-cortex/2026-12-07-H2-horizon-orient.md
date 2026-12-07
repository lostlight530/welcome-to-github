# H2 — 2026-12-07 / pure membership versus current effect

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H2
Canonical Identity: welcome/horizon/H2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-07
Logical Timezone: Asia/Shanghai
Execution Date: 2026-12-07
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 3480a4f09b88ba577f629ea2da75ef6f6b0ddcc9
Run Identity: welcome-to-github/H2/20261207/scoped-batch-membership
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Source Identity: OpenAI 892d4ae + a63c611 + b5814b4
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: PINNED_PATCH_REVIEW / NO_EXTERNAL_RUNTIME
Host Applicability: NOT_ASSESSED_FOR_ADOPTION / NO_HOST_CHANGE
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: THREE_COMMITS_ONE_PUBLISHER / NO_RUNTIME_PROMOTION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Original H1 and W49 H3 PR #1135 merged at 3480a4f09b88ba577f629ea2da75ef6f6b0ddcc9. Fresh-main readback 3480a4f09b88ba577f629ea2da75ef6f6b0ddcc9.
Original final head e8625fa4e32f8e1aad4e5827e7c755060758c075; exact input retention was checked. This is Native orientation, not Independent A2.

## SIGNAL_CLASSIFICATION
- [fix: skip empty AnyLLM reasoning blocks (#6482)](https://github.com/openai/openai-agents-python/commit/892d4ae5a57f785f18c8ada1bfd930bdc0387a29), commit 2026-12-06T22:48:46Z; one OpenAI publisher lineage.
- [Avoid quadratic searches when saving function tool batches to sessions (#6249)](https://github.com/openai/openai-agents-python/commit/a63c6112882b1c6d9bee9a74b057208d6dd10d92), commit 2026-12-06T08:14:35Z; one OpenAI publisher lineage.
- [docs(mcp): explain when to refresh tools after reconnecting (#6471)](https://github.com/openai/openai-agents-python/commit/b5814b418b6fbd806b68ee9dd1e1c966b949bebf), commit 2026-12-06T06:06:26Z; one OpenAI publisher lineage.
Source/test inspection adds bounded interpretation, not independent runtime verification.

## ORIENTATION_NOTES
1. An exact-type/domain gate justifies an optimization only on admitted inputs; fallback is part of the observable contract.
2. Set equality can preserve membership while erasing order or multiplicity. The upstream guard separately rejects duplicate IDs and demands one exact Agent instance.
3. Custom comparison failure after four source-test tool invocations contradicts the inference 'no history append means no effect'. The test is inspected, not executed here.
4. A complete call/output batch need not prove historical authorization, semantic output correctness or effect-sink completion.
5. A persisted prefix changes the optimization branch; fresh whole-list membership is not sufficient to justify every incremental path.
6. cache_tools_list=False does not prove fresh argument validation on direct calls after reconnect. Explicit discovery refresh and dynamic filter context are distinct.
7. A fresh schema can still coexist with stale credentials, changed policy or wrong resource generation.
8. Empty typed reasoning must not become a field-name string; suppressing an empty provider block does not prove all nonempty reasoning faithful.
9. Three commits are one publisher lineage; this orientation adds contrary cases rather than new source independence.

## NO_DECISION_SECTION
NO_HOST_PROMOTION. Do not infer deployment impact or change dependencies.
External Risk: effect/session divergence, stale discovery and typed-content loss. Local Incident: NOT_ESTABLISHED. Existing Defense: NOT_MEASURED. Measured Effectiveness: NOT_COMPUTED.

## EVIDENCE_DELTA
NEW_EVIDENCE: actual merged original input and fresh-main custody.
CORRECTED_INTERPRETATION: admission-domain, saved-prefix, schema freshness, authority freshness and effect completion are separate predicates.
NEW_COUNTEREVIDENCE: foreign-agent duplicate IDs; custom equality after committed effects; fresh schema with expired authority.
UNCHANGED_BOUNDARY: no external SDK run or host implementation.
UNKNOWN_RETAINED: provider behavior, workload speed, deployment uptake and effect witnesses.
NEXT_RETEST_CONDITION: fixed SDK/runtime, exact admitted and fallback types, effect-side tracing, reconnect plus policy rotation.

## NEXT_HANDOFF
W49 action remains linked to its own merged decision. W50 and December are OPEN; D7 separate.

## BOUNDARY_CHECK
Only research records; no host code, runtime, workflow, permissions, data, dependency, sealed history or frontend changes.

## Same-day structural clarification — actual 2026-12-07
Input: [original same-day H1](2026-12-07-H1-signal-observe.md).
This adds explicit contract routing fields; original merged dependency, source claims and execution limits above are unchanged.
