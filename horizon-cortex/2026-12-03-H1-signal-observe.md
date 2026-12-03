# Horizon H1 Daily — 2026-12-03 / limits before indexing and completion before success

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-03
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: b5e7860936f2102e23b8a8bb365a3bcbb0c39d00
Run Identity: welcome-to-github/H1/20261203/sandbox-boundary-review
Source Identity: openai/openai-agents-python PR6365 / PR6338 / PR6377
Source Authority For Claim: PRIMARY_IMPLEMENTATION_PATCH_AND_ATTRIBUTED_TEST_REPORT
Independent Verification: SELECTED_PATCH_REVIEW / SDK_NOT_EXECUTED
Host Applicability: UNKNOWN / NO_HOST_ADOPTION
Evidence Class: EXTERNAL_RISK_CLASS / PRIMARY_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: NEW_MERGED_PATCHES / NOT_INDEPENDENT_PUBLISHER_CORROBORATION
Original Execution Status: BOUNDED_SOURCE_OBSERVATION_EXECUTED
Current Path Status: NEW_CANDIDATE_AT_AUTHORING
Task Status: PARTIAL_SOURCE_REVIEW
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Prior: [December 2 H1](2026-12-02-H1-signal-observe.md).
Yesterday examined exact approvals, defaults and persisted readers.
Today inspects separate sandbox resource-bound and completion mechanisms.
These are new source objects, not a new SDK release verified by this review.
Three changes share one upstream publisher lineage.
No model, platform, incident count or exploit severity is inferred.

## EXTERNAL_SOURCE_RECORDS
- Source ID: SDK6365
- URL: https://github.com/openai/openai-agents-python/pull/6365
- Merge: e272023f0953a9adb63085f1dde6c3d62eb966de, 2026-12-02T22:49:46Z = Shanghai December 3.
- Evidence Tier: first-party implementation; author test totals are EXTERNAL_CLAIM.
- External Evidence: archive_extraction.py replaces eager ZipFile indexing with a member-limited reader when max_members is set.
- Confidence: selected diff supports branch/control ordering; deployed behavior unmeasured.
- Uncertainty: Python private ZIP internals, variant coverage and runtime limits not independently exercised.
- Source ID: SDK6338
- URL: https://github.com/openai/openai-agents-python/pull/6338
- Merge: b99ff4e6e9170fbfe838c99c8b2ab9e84ee69f1d, 2026-12-02T22:46:54Z.
- External Evidence: live container handle and recorded created-volume names bind cleanup targets.
- Source ID: SDK6377
- URL: https://github.com/openai/openai-agents-python/pull/6377
- Merge: f7603124ff4e4d4f1628265082131293946df7ec, 2026-12-02T20:25:56Z.
- External Evidence: named-pipe path avoids destructive write shutdown and requires exit_code == 0.

## RAW_SIGNAL_LOG
1. ZIP old path built a complete index before checking max_members.
2. New path checks each extractable member before appending it.
3. Root markers do not count as extractable members.
4. max_members=None deliberately keeps the standard reader; it is not bounded by this patch.
5. The second directory pass preserves overlap/successor boundaries; it is not another experiment.
6. Cleanup stores a live handle's container ID instead of reading mutable state.container_id at deletion.
7. Created/replacement volumes retain original names; adopted containers still depend on saved-state names.
8. Cross-process ownership is explicitly not established by the cleanup change.
9. Uploading bytes does not establish remote command completion.
10. Missing exit status now rejects instead of being accepted as success.
11. Upstream named-pipe verification used a simulated transport; native Windows Docker end-to-end was not reported.
12. Upstream Linux upload comparisons are attributed maintainer runs, not this producer's runs.

## COUNTEREVIDENCE_AND_SCOPE
A late post-index limit cannot prove bounded indexing memory.
A bounded member count does not by itself bound total extracted bytes or all parser work.
Same logical container/session name does not prove same resource incarnation.
A completed transport with missing process status is insufficient for success.
An exit-zero command does not prove scientific or business semantics.
Local Evidence Available: NO local SDK/container incident evidence.
No Docker installed/launched, SDK installed, paid API invoked or host runtime changed.

## NEXT_HANDOFF
H2 begins only after this original PR merges and the final input is freshly read from main.
Independently examine unlimited-reader negative control, adopted-resource ownership and missing-status refusal.
W49 and December remain OPEN; no Independent A1/A2 or D credit.

## BOUNDARY_CHECK
Only this new research record is proposed.
No frontend, host code, formal data, historical archive, dependency, Actions or scheduler change.
