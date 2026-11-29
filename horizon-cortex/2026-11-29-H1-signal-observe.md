# H1 Daily Signal Observe — 2026-11-29 / confirmation trace attribution
## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-11-29
Logical Timezone: Asia/Shanghai
Agent: GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 06b08ac6c858e16584501a20e4d82d46cb8cb440
Run Identity: welcome-to-github/horizon/H1/2026-11-29/GPT_NATIVE/06b08ac6c858/confirmation-trace-01
Source Identity: google/adk-python PR #8426 / 6ad4099d8aa3290311752c866d2b5b68a3563f86
Source Authority For Claim: PRIMARY_PROPOSED_SOURCE_PATCH
Independent Verification: SELECTED_PATCHES_AND_METADATA_INSPECTED / SDK_NOT_EXECUTED
Host Applicability: UNKNOWN
Evidence Upgrade Basis: BOUNDED_SOURCE_REVIEW / OPEN_UNMERGED / NO_RELEASE_PROMOTION
Original Execution Status: SOURCE_REVIEW_EXECUTED / FULL_CHECKER_NOT_EXECUTED
Current Path Status: PROPOSED_DRAFT_PR / NOT_MERGED_AT_AUTHORING
Task Status: BOUNDED_PROPOSAL_SIGNAL / NO_ACCEPTED_RELEASE_SIGNAL
Write Scope: horizon-cortex/2026-11-29-H1-signal-observe.md
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
- Pinned policy blob 060eaff65437bda48718a9703477815c574a9846; checker blob 5736c90f56a59728db380180557256a151b1ea83; previous H1 blob a69813a287c1bfc564ec6ff76ff85d1b758b5783. Current target path returned 404 at pinned main. Open PR search empty at initial preflight; no complete tree acquired. W48/November not closed; W47 completeness not reaudited.
- Observed 2026-11-29 Shanghai via GitHub API. Previous H1 concerned conversation termination; this lead concerns decision observability before an action. No claim of publication today or corpus-wide novelty.

## EXTERNAL_SOURCE_RECORDS
Source ID: SRC-20261129-H01
URL: https://github.com/google/adk-python/pull/8426
Title: feat(telemetry): record tool confirmation decisions as span events
Publisher: ADK repository contributor
Source Publication Time: 2026-11-28T12:01:52Z
Source Revision: head 6ad4099d8aa3290311752c866d2b5b68a3563f86; base 03725e8c67ca27b2c07569797a0c18e867e0b217; OPEN / UNMERGED
Evidence Tier: PRIMARY_PROPOSED_PATCH
Confidence: selected exact code hunks support proposed event placement and fields; actual export and enforcement not verified
Inspected Surface: tools/_caller.py, telemetry/_adk_attributes.py, telemetry/tracing.py; test file listed but not inspected
Independent Evidence: one PR lineage; author tests not reproduced

## RAW_SIGNAL_LOG
- Proposed caller emits a confirmation event when tool context contains a decision, before the plugin callback and gate. The helper returns immediately when the current span is not recording. This is a proposed observability feature, not a new authorization gate.
- Event attributes include tool name, confirmed boolean and SHA-256 of safe_json_serialize(args); call ID included only when present. Confirming principal is deliberately absent. Attribute names are provisional ADK-owned names. Event timestamp is observation time at consumption, not independently verified human decision time.
- A confirmed event can precede callback override, refusal or a failed effect. A non-recording span produces no event even when confirmation exists. Hash is not an authenticated authorization receipt. No release or NEXUS adoption established.

## Counterevidence Gate
- Missing trace can mean non-recording or exporter loss rather than absent authorization. A digest cannot by itself prove principal, policy revision, effective resolved target or successful effect.
- A trace containing a denial does not prove the external effect sink never changed; a positive decision does not prove the effect occurred. Test actual gate and sink independently.
- Author reports tests, not independently reproduced. No OpenTelemetry normative change inferred.

## EVIDENCE_DELTA
- NEW_EVIDENCE: exact pre-gate event placement, optional call ID and span-recording guard at pinned proposed revision.
- CORRECTED_INTERPRETATION: decision-consumption telemetry is not an authority receipt, invocation outcome or completion.
- UNCHANGED_BOUNDARY: SOURCE_PATCH != RELEASE != HOST_ADOPTED.
- NEW_COUNTEREVIDENCE: non-recording span suppresses an otherwise present decision; principal absent by design.
- UNKNOWN_RETAINED: acceptance, release, exporter loss, actual callback/gate behavior, host applicability.
- NEXT_RETEST_CONDITION: accepted revision; controlled approved/denied/ordinary calls, recording on/off, callback override, export failure and independent sink readback; bind authority separately.

## NEXT_HANDOFF
H2 only after same-day H1 merges and exact artifact is reread from fresh main. Review test hunks and telemetry semantics; no duplicate source credit.

## BOUNDARY_CHECK
Remote source inspection executed. Full horizon-cortex/check.py, ADK suite and host runtime NOT_EXECUTED. No historical or host modification; Human Maintainer review required.
