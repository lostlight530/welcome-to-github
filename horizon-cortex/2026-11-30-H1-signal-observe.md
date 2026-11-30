# H1 Daily Signal Observe — 2026-11-30 / continuation identity versus raw stream identity

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-11-30
Logical Timezone: Asia/Shanghai
Agent: GPT-6.2 / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: d277dd57f15c9b326ec0908fa246bf94b8cb443b
Run Identity: welcome/horizon/H1/2026-11-30/d277dd57/continuation-identity
Source Identity: openai/openai-agents-python PR 6258 / 439598c82e674375b4dce343ce420eafa84b403a
Source Authority For Claim: PRIMARY_PROPOSED_PATCH
Independent Verification: EXACT_DIFF_AND_METADATA_READ / SDK_NOT_EXECUTED
Host Applicability: UNKNOWN
Evidence Upgrade Basis: BOUNDED_NEW_PROPOSAL / NO_RELEASE_PROMOTION
Original Execution Status: SOURCE_REVIEW_EXECUTED / FULL_CHECKER_NOT_EXECUTED
Current Path Status: PROPOSED_DRAFT_PR / NOT_MERGED_AT_AUTHORING
Task Status: BOUNDED_PROPOSAL_SIGNAL / NO_ACCEPTED_RELEASE_SIGNAL
Write Scope: horizon-cortex/2026-11-30-H1-signal-observe.md
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
- Exact current main, open-PR query, tree and branch-name query inspected. Prior H1 blob a3eef76be9b8dcaad1042cf81065dc5d0e4c861c; evidence policy 060eaff65437bda48718a9703477815c574a9846; checker 5736c90f56a59728db380180557256a151b1ea83.
- Bounded upstream PR discovery for ADK, MCP Python SDK and Agents SDK since Nov29. Selected this new source relative to yesterday's confirmation trace question; not a comprehensive ecosystem scan. W48 closed; November natural-month FINAL not due at this observation.

## EXTERNAL_SOURCE_RECORDS
Source ID: SRC-20261130-H01
URL: https://github.com/openai/openai-agents-python/pull/6258
Title: Keep placeholder response IDs out of continuation and compaction
Source Publication Time: 2026-11-29T21:18:05Z
Source Revision: 439598c82e674375b4dce343ce420eafa84b403a; base cecd9eb2152c5b1d617bacb7cedbec726cf7ab45; OPEN / UNMERGED at 2026-11-30 Shanghai
Evidence Tier: PRIMARY_PROPOSED_PATCH
Confidence: exact diff supports the proposed normalization and legacy checkpoint recovery; no provider reproduction.
Inspected Surface: fake_id.py, run_loop.py, run_state.py and two regression-test files in PR diff.

## RAW_SIGNAL_LOG
- Proposed normalization maps the SDK placeholder to None for continuation while retaining raw stream events; request ID is not removed.
- Legacy checkpoint repair scans saved responses backward for the last non-None normalized response ID. A pending session-write placeholder is separately replaced with None. An unrecoverable original external seed cannot be inferred from the placeholder.
- Proposed test fixtures distinguish raw stream IDs from normalized IDs, legacy checkpoint handoff with/without an earlier valid ID, and pending-write compaction. Author test claims are not this run's execution receipts.
- Identity suitable for displaying or transporting a normalized event is not necessarily an authority-bearing continuation handle. This is an SDK source proposal, not protocol standard or NEXUS adoption.

## Counterevidence Gate
A real response ID must survive normalization; all-placeholder history has no recoverable handle; a non-placeholder string is not automatically valid for the provider or current authorization scope. Raw receipt presence does not prove successful continuation.

## EVIDENCE_DELTA
- NEW_EVIDENCE: exact source proposal and test shapes for separating raw and continuation identity.
- CORRECTED_INTERPRETATION: serialized checkpoint presence does not imply a recoverable external seed.
- UNCHANGED_BOUNDARY: SOURCE_PATCH != RELEASE != HOST_ADOPTED.
- NEW_COUNTEREVIDENCE: legitimate missing continuation ID despite raw response event.
- UNKNOWN_RETAINED: acceptance, live provider continuation, seed authority, host applicability.
- NEXT_RETEST_CONDITION: accepted exact revision, real/placeholder/missing/stale IDs and provider-bound continuation receipts.

## NEXT_HANDOFF
H2 must reread this same-day H1 from merged main before orientation; no independent-source credit for inheritance.

## BOUNDARY_CHECK
GitHub source/diff and contract inspection executed; full checker, SDK and host runtime NOT_EXECUTED. No host or historical modification. Draft requires Human Maintainer.
