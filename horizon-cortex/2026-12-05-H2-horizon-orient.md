# H2 Daily — 2026-12-05 / preserve policy, not just state shape

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H2
Canonical Identity: welcome/horizon/H2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-05
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: ac4a89289d744d510d8fd863fe9a6b9d83898fda
Run Identity: welcome-to-github/H2/20261205/postmerge-counterexamples
Source Identity: ADK b207369 + b454d28; OpenAI 2f8a270
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SELECTED_PATCH_REVIEW / SDK_NOT_EXECUTED
Host Applicability: NOT_ASSESSED_FOR_ADOPTION / NO_HOST_CHANGE
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: IMPLEMENTATION_DELTA_WITH_DECLARED_TESTS / TWO_PUBLISHERS
Original Execution Status: BOUNDED_ORIENTATION_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Same-day source record: [2026-12-05-H1-signal-observe.md](2026-12-05-H1-signal-observe.md)
Original same-day observation: [#1121](https://github.com/lostlight530/welcome-to-github/pull/1121).
Final head: 08e1504fca78b400dfde1785d11eb58a9410bf18.
Actual merge: ac4a89289d744d510d8fd863fe9a6b9d83898fda.
Fresh main read: ac4a89289d744d510d8fd863fe9a6b9d83898fda; owning input retained exactly.
This is Native orientation, not ten-repository Independent A2.

## SIGNAL_CLASSIFICATION
- [ADK resume-input restoration](https://github.com/google/adk-python/commit/b207369167d22d59c8c4e4f5b355335959e1fbf6), b207369167d22d59c8c4e4f5b355335959e1fbf6, commit time 2026-12-04T20:46:10Z.
- [ADK item rerun-policy copy](https://github.com/google/adk-python/commit/b454d287d4695307b3584bbc8361eb686f157241), b454d287d4695307b3584bbc8361eb686f157241, commit time 2026-12-04T21:51:32Z.
- [OpenAI response-shape failure boundary](https://github.com/openai/openai-agents-python/commit/2f8a270dc9f580098a5eac33d0755655ef2467c4), 2f8a270dc9f580098a5eac33d0755655ef2467c4, commit time 2026-12-04T23:06:51Z.
Two publisher lineages; selected implementation/test source, not local SDK execution.

## ORIENTATION_NOTES
1. A timestamp can preserve order while losing invocation membership; a matching time is not a causal-parent receipt.
2. Input text copied from another parallel branch is a counterexample to text-equality based recovery.
3. Restoring every earlier event can import rewound or stale-invocation content; absence of eligible active input must remain a skip.
4. A wrapper may need rerun=True to coordinate pending children while a completed child retains rerun=False.
5. Explicit False, implicit default False and a resolved outer True are three distinct policy states.
6. A clone that preserves public type and outer flag can still change the allowed item execution trace.
7. Preserving explicit override needs a positive True control; forcing every child False would also be incorrect.
8. A non-streaming request receiving a streaming-shaped response is a local protocol mismatch, not proof of provider non-execution.
9. Cleanup failure must not erase the primary diagnostic, but retaining exception type alone does not establish safe retries.
10. Removing rejected response references from traceback locals limits that exposure surface; it is not a full privacy proof.

## Local Applicability
Opportunity: make future recovery review bind input to active invocation, branch and explicit policy provenance before interpreting a successful resume.
No host package, runtime, NEXUS pipeline or credential changed.
No local incident or affected deployment population established.

## Remaining Uncertainty
External SDK regressions, provider variants, cancellation interleavings and released-version uptake NOT_EXECUTED.
Upstream tests constrain declared examples, not all histories.
Same-assistant review is not independent Human Review.

## NO_DECISION_SECTION
NO_HOST_PROMOTION. Retain candidate predicates before adoption:
- active invocation and branch match;
- explicit versus default item policy retained;
- local diagnostic and authoritative remote effect evaluated separately.

## EVIDENCE_DELTA
NEW_EVIDENCE: actual merged input custody and fresh main retention.
CORRECTED_INTERPRETATION: state shape, timestamp order and exception compatibility are not semantic equivalence.
UNCHANGED_BOUNDARY: source review != SDK reproduction != host adoption.
NEW_COUNTEREVIDENCE: cross-branch identical text, outer/item flag divergence, cleanup after an unknown remote effect.
UNKNOWN_RETAINED: real deployment incidence and complete behavioral coverage.
NEXT_RETEST_CONDITION: pinned runtime with distinct invocation/branch, explicit/unset and authoritative effect controls.

## NEXT_HANDOFF
W49 and December remain OPEN. No weekly/monthly FINAL, D-series or Independent task credit.

## BOUNDARY_CHECK
Only this new orientation record; no host runtime, archives, dependencies, Actions, permissions or frontend change.

## Same-day cloud source refinement / 2026-12-05

Producer of this supplement: ChatGPT cloud reviewer; original H2 author, cutoff, run identity and status above remain unchanged. This is not another H2 run or host adoption.

The [resume-input patch](https://github.com/google/adk-python/commit/b207369167d22d59c8c4e4f5b355335959e1fbf6) has two distinct predicates in the added insertion-index helper. The duplicate-input guard checks exact node path, user content without function responses, scope and branch. Its invocation condition accepts an absent current or event invocation ID; the later anchor selection filters differing invocation IDs when the current ID is present. Do not collapse these into a strict universal invocation-equality guarantee. The anchor search also admits descendant paths; branch/scope checks in the duplicate guard alone do not prove all anchors have equal branch/scope.

| Candidate control | Required observation before host promotion |
| --- | --- |
| Same text, different populated invocation IDs | No cross-invocation restoration |
| Existing user input with absent invocation ID | Distinguish compatibility skip from authenticated ownership |
| Descendant anchor with differing branch/scope | Inspect actual insertion position and subsequent context visibility |
| Pending confirmation/function response | Preserve response order and avoid duplicate synthetic input |
| No eligible active node anchor | Observe skip, not invented input |

The [copy-policy patch](https://github.com/google/adk-python/commit/b454d287d4695307b3584bbc8361eb686f157241) separately preserves item policy and explicit-field membership; copying with an explicitly supplied override is a different operation from a policy-preserving copy. Record the effective outer flag, item flag, field membership and actual replay trace separately. The [response-shape patch](https://github.com/openai/openai-agents-python/commit/2f8a270dc9f580098a5eac33d0755655ef2467c4) preserves a local diagnostic and removes a local response reference; it cannot prove absence of a remote effect.

Status: SOURCE_PREDICATE_REFINED / RETEST_NOT_EXECUTED / NO_HOST_PROMOTION. These are selected primary-source diff observations and proposed counterexamples, not upstream test execution or a measured production failure. Source publisher count and original research credit unchanged.

### December 1–5 continuity — recovery eligibility is conjunctive

Cloud continuation, 2026-12-05; earlier observations and their cutoffs are not replaced. Read the five H1/H2 owners, including the Dec02 identity-header correction in #1113 and Dec04 documentary refinement #1119.

| Prior owning observation | Independent obligation carried into today's orientation | Discriminating failure |
| --- | --- | --- |
| [Dec01 H2](2026-12-01-H2-horizon-orient.md) | raw response/event identity versus usable continuation and provider acceptance | placeholder identity survives serialization but cannot be used for continuation |
| [Dec02 H2](2026-12-02-H2-horizon-orient.md) | exact decision and default provenance | explicit denial disappears when later default changes |
| [Dec03 H2](2026-12-03-H2-horizon-orient.md) | resource incarnation, bound before allocation, terminal write status | same logical name denotes replacement resource; sent bytes do not establish completion |
| [Dec04 H2](2026-12-04-H2-horizon-orient.md) | authenticated principal, effect identity and authoritative outcome | lost reply after commit; same credential under multiple labels |
| Dec05 H2 | active invocation/branch/scope and explicit item policy | same text or copied outer flag changes eligibility or replay |

Candidate recovery eligibility is a conjunction of relevant identity, decision, resource, authority and policy predicates; an unknown required predicate yields unresolved eligibility, not a silent allow. Effect settlement is a separate question, even if recovery eligibility passes. Negative control: a saved exact denial and a valid historical receipt can coexist with a changed resource generation; neither receipt nor successful restore grants a fresh effect.

The five dates are different source observations (some share SDK lineage), not a five-run host experiment. Prior #1113/#1119 changes clarified metadata and evidence relations; they did not install any runtime. NO_HOST_PROMOTION / external retest NOT_EXECUTED; no new H2, source or periodic credit.
