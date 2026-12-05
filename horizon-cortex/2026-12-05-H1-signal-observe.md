# horizon-cortex H1 — 2026-12-05 / resume context and copy-policy identity

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-05
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 4a885cd3c73932127a9bfcad34a0553743497b27
Run Identity: welcome-to-github/H1/20261205/resume-copy-error-source-review
Source Identity: ADK b207369 + b454d28; OpenAI 2f8a270
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SELECTED_PATCH_REVIEW / SDK_NOT_EXECUTED
Host Applicability: NOT_ASSESSED_FOR_ADOPTION / NO_HOST_CHANGE
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: IMPLEMENTATION_DELTA_WITH_DECLARED_TESTS / TWO_PUBLISHERS
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Prior: [Dec04](2026-12-04-H1-signal-observe.md).
Today's observation extends principal/effect identity into restored task context and copied execution-policy identity.
The sources were committed late Dec04 UTC / early Dec05 Asia/Shanghai; commit time is not a demonstrated deployment transition.

## EXTERNAL_SOURCE_RECORDS
- [ADK resume-input restoration](https://github.com/google/adk-python/commit/b207369167d22d59c8c4e4f5b355335959e1fbf6), b207369167d22d59c8c4e4f5b355335959e1fbf6, commit time 2026-12-04T20:46:10Z.
- [ADK item rerun-policy copy](https://github.com/google/adk-python/commit/b454d287d4695307b3584bbc8361eb686f157241), b454d287d4695307b3584bbc8361eb686f157241, commit time 2026-12-04T21:51:32Z.
- [OpenAI response-shape failure boundary](https://github.com/openai/openai-agents-python/commit/2f8a270dc9f580098a5eac33d0755655ef2467c4), 2f8a270dc9f580098a5eac33d0755655ef2467c4, commit time 2026-12-04T23:06:51Z.
First-party source and declared regression cases were read at fixed commits.
Upstream check-run metadata for the two ADK commits lists successful checks; no exact upstream test total is inherited.
No external SDK, provider, credentials, production service or paid API was invoked.

## SOURCE_OBSERVATIONS
1. ADK restores the transient single-turn node input before its first active event during resume, keeping trailing function responses last.
2. Resume matching separates node path/descendants, invocation identity, isolation scope and branch rather than using one shared root message.
3. Already present input and absence of an eligible prior node event are skip conditions; rewound events are filtered by active-event selection.
4. The source tests specify approval/rejection, repeated confirmation, parallel nodes and current-invocation input expectations; inspecting tests is not executing them.
5. ADK distinguishes the outer parallel-worker rerun flag from the item's own rerun default; model copy carries the per-item value when not overridden.
6. Unset field provenance is retained separately from the outer resolved value; object-copy success alone does not establish preserved execution policy.
7. OpenAI rejects unexpected streaming-shaped responses on non-streaming calls while retaining an AttributeError compatibility boundary.
8. Cleanup errors are prevented from replacing that primary response-shape error, and rejected response references are removed from traceback locals.
9. Successful transport, a typed local exception and downstream side effects are different predicates; no error message proves non-occurrence.
10. The three commits have two publisher lineages, not three independent replications; actual deployment or host uptake was not observed.

## FAILURE_AND_COUNTEREVIDENCE
A restored input can be in the right text sequence but belong to the wrong invocation or branch. A clone can preserve its outer worker flag while changing per-item policy. A response failure can be correctly reported while an external effect remains unresolved.
Negative cases include a different branch, stale invocation, already seeded input, explicit rerun override, repeated resume and unexpected SSE on a non-streaming request.
These sources do not prove every event-history, cancellation or provider variant is covered.

## EVIDENCE_DELTA
NEW_EVIDENCE: two ADK implementation changes and one OpenAI implementation change with source-level regression cases.
CORRECTED_INTERPRETATION: serialized/copied state and locally handled errors do not establish the same task semantics or remote effect.
UNCHANGED_BOUNDARY: source review and upstream check metadata are not local SDK execution, adoption or independent validation.
NEW_COUNTEREVIDENCE: equal outer flags with different item flags; equal input text under different invocation/branch identities.
UNRESOLVED: deployed SDK versions, full provider diversity, independent failure rates and actual host applicability.
NEXT_RETEST_CONDITION: separately authorized exact-revision execution with node/invocation/branch identities, explicit/unset policy controls and observable effect receipts.

## BOUNDARY_CHECK
Only this new welcome/horizon/H1 record. No host code, formal data, archives, Actions, dependency, permissions or frontend changes.
W49 and December remain OPEN; no Independent A1/A2, D-series or closed-month credit.

## NEXT_HANDOFF
H2 starts after this original record is merged and freshly read from main; review contrary cases rather than repeat the source list.
