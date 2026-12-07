# H1 — 2026-12-07 / Scoped batching is not effect recovery

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-07
Logical Timezone: Asia/Shanghai
Execution Date: 2026-12-07
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: af48eba4e261709d18274be541081b2bdabcd405
Run Identity: welcome-to-github/H1/20261207/scoped-batch-membership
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
Previous Dec06 observation distinguished null/exhaustion, diagnostics and cwd. Today adds exact batch guard and reconnect freshness evidence.

## EXTERNAL_SOURCE_RECORDS
Source ID: OA-892D4AE / OA-A63C611 / OA-B5814B4
URL: fixed commits below
Evidence Tier: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Confidence: HIGH for selected patch predicates; UNVERIFIED for installed outcomes
- [fix: skip empty AnyLLM reasoning blocks (#6482)](https://github.com/openai/openai-agents-python/commit/892d4ae5a57f785f18c8ada1bfd930bdc0387a29), commit 2026-12-06T22:48:46Z; one OpenAI publisher lineage.
- [Avoid quadratic searches when saving function tool batches to sessions (#6249)](https://github.com/openai/openai-agents-python/commit/a63c6112882b1c6d9bee9a74b057208d6dd10d92), commit 2026-12-06T08:14:35Z; one OpenAI publisher lineage.
- [docs(mcp): explain when to refresh tools after reconnecting (#6471)](https://github.com/openai/openai-agents-python/commit/b5814b418b6fbd806b68ee9dd1e1c966b949bebf), commit 2026-12-06T06:06:26Z; one OpenAI publisher lineage.

## RAW_SIGNAL_LOG
1. The AnyLLM flattening guard rejects the default BaseModel iterator after content attributes yield no text; otherwise an empty content field could become the literal field name through pair iteration.
2. The source test adds both nonempty and empty content cases and expects streaming reasoning deltas only for nonempty chunks. This is a source-level predicate, not our execution of a model provider.
3. The session fast path requires a list of at least eight items, exact native ToolCallItem / output dictionary shapes, one exact Agent instance, distinct nonempty string call IDs and equality of call/output ID sets.
4. The guard rejects custom classes, extra/private model state, non-string keys and values outside the declared scalar domain; fallback preserves custom equality behavior instead of claiming those cases are pure.
5. The added source test intentionally raises from custom equality after four tool invocations while the session contains only the original user input. An absent saved result is not evidence that the effect never occurred.
6. The guard is conditional on the persisted-prefix and session-view branches. Avoiding a quadratic search does not provide a measured wall-clock improvement for arbitrary workloads.
7. The MCP documentation states cache_tools_list=False does not guarantee a fresh required-argument schema for direct call_tool after reconnecting the same server object.
8. Explicit list_tools refresh is required before such a direct call; dynamic filters additionally require the run_context and agent arguments. Discovery freshness is not credential freshness or authorization.
9. Two selected commits are Dec06 UTC/Shanghai and one is Dec07 Shanghai. New to today's review is not synonymous with published today.
10. All three are from one publisher. External SDK/provider/MCP executions remain NOT_EXECUTED, and no local incident, adoption or effect-recovery rate is established.

## FAILURE_AND_COUNTEREVIDENCE
Four tool effects can coexist with an unsaved session batch. Set equality alone loses multiplicity and agent scope; the upstream exact-type/domain guard is essential, not an optional performance detail.
External Risk: hidden effect/history divergence. Local Incident: NOT_ESTABLISHED. Existing Defense: NOT_MEASURED. Measured Effectiveness: NOT_COMPUTED.

## EVIDENCE_DELTA
NEW_EVIDENCE: pinned current source on empty typed blocks, pure native batch admission and reconnect schema refresh.
CORRECTED_INTERPRETATION: false caching flag is not a freshness receipt; saved history is not the effect ledger.
UNCHANGED_BOUNDARY: no host runtime or external SDK execution.
NEW_COUNTEREVIDENCE: custom comparison can fail after effects; duplicate or foreign-agent IDs can share an unscoped set.
UNKNOWN_RETAINED: installed releases, provider behavior, latency and external effect settlement.
NEXT_RETEST_CONDITION: pinned SDK plus custom item, partial prefix, reconnect and effect-sink traces.

## NEXT_HANDOFF
H1 original merge and fresh-main input read required before H2. W49 decision is a separate record in this branch.

## BOUNDARY_CHECK
No code, dependency, data, archive, credentials, permissions, Actions, scheduler or frontend changes.
