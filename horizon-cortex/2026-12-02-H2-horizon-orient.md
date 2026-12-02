# H2 Daily — 2026-12-02 / preserved decisions across default and schema changes

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H2
Canonical Identity: welcome/horizon/H2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-02
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED / NOT_JULES_REPLAY
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 19beacd402a6caba12002a3f8a6c80d192a2afee
Run Identity: welcome/horizon/H2/20261202/exact-default-schema-review
Source Identity: openai/openai-agents-python v0.26.2 / 24c238d28c9910d78d6166a91ddb3cc3c3b2efd0 / PR6293
Source Authority For Claim: FIRST_PARTY_RELEASE_METADATA_AND_PATCH
Independent Verification: MERGED_INPUT_READBACK / SELECTED_PATCH_AND_COMPATIBILITY_CORPUS_REVIEW / SDK_NOT_EXECUTED
Host Applicability: UNKNOWN
Evidence Upgrade Basis: ADDITIONAL_SOURCE_SURFACE / SAME_UPSTREAM_LINEAGE / NO_RUNTIME_PROMOTION
Original Execution Status: BOUNDED_SOURCE_ORIENTATION_EXECUTED
Current Path Status: DRAFT_CANDIDATE_NOT_MERGED_AT_AUTHORING
Task Status: BOUNDED_ORIENTATION / NO_HOST_DECISION
Write Scope: horizon-cortex/2026-12-02-H2-horizon-orient.md
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
- Original H1 [PR #1103](https://github.com/lostlight530/welcome-to-github/pull/1103) merged at 2026-12-02T04:55:31Z; merge commit 19beacd402a6caba12002a3f8a6c80d192a2afee.
- Fresh main 19beacd402a6caba12002a3f8a6c80d192a2afee retains the full input at blob 3b4ed58449b940476d491b37569b181059e56739, read back after merge.
- Input author-time LOCAL_CANDIDATE wording describes its earlier authoring state, not current delivery.
- Input file: [2026-12-02-H1-signal-observe.md](2026-12-02-H1-signal-observe.md).
- Horizon is not NEXUS or Parallax.

## SIGNAL_CLASSIFICATION
- [v0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2) and [PR6293](https://github.com/openai/openai-agents-python/pull/6293) are one upstream lineage.
- Historical issue6072 dated November18 is not a newly occurring December2 incident.
- Selected run_context patch retains approved/rejected call IDs separately from default_decision.
- Selected run_state patch emits ordinary1.22 but requires1.26 for stored defaults or guarded saved descendants.
- Additional inspected surface: tests/fixtures/run_state/README.md in that PR distinguishes historical_writer output from canonical_compatibility relabeling.
- Corpus source and test descriptions are upstream evidence, not executions by this reviewer.


## ORIENTATION_NOTES
- Exact deny(c1) followed by default allow via c2 must retain deny(c1); an undecided c3 is a different authorization object.
- Symmetric counterexample: exact allow(c1) followed by default deny must not silently erase the exact decision either.
- Legacy conversion can preserve stored call IDs and messages but cannot reconstruct an exact decision already absent from a historical payload.
- Legacy unowned sticky grants are stripped rather than assigned a guessed owner; retention of bytes is not authority reconstruction.
- Ordinary1.22 success is a negative control for compatibility, not proof that default-bearing1.26 is readable by older software.
- A parent containing a guarded/default-bearing child requires the stronger schema even when the parent's own local fields look ordinary.
- Explicit rollback to an older writer is not proven safe merely because the latest snapshot was written successfully.
- Corpus README says some fixtures are relabeled canonical compatibility cases, not historical released writer output.
- This distinction prevents counting a constructed compatibility payload as an independently observed past checkpoint.
- Complete reader population, deployment ordering and host SDK installation remain UNKNOWN.
- No wheel installed, SDK tests executed, paid API called, or host state changed.
- Re-reading the same publisher is reviewer inspection, not independent publisher corroboration.

## NO_DECISION_SECTION
NO_DECISION / NO_HOST_PROMOTION.
Keep exact decision, default policy, object ownership, serialization format, reader acceptance and external effects distinct.
No external SDK release becomes a host migration requirement through this orientation.

## EVIDENCE_DELTA
- NEW_EVIDENCE: merged input custody plus compatibility-corpus provenance distinctions examined.
- CORRECTED_INTERPRETATION: conversion preserves present historical fields, not missing historical decisions.
- UNCHANGED_BOUNDARY: SOURCE_FIX != SDK_REPRODUCTION != HOST_ADOPTION.
- NEW_COUNTEREVIDENCE: relabeled compatibility fixtures cannot prove a released historical writer produced those bytes.
- UNKNOWN_RETAINED: nested actual resume, reader fleet, host applicability, provider and external effect receipts.
- NEXT_RETEST_CONDITION: pinned SDK environment with exact/default sequences, old/new readers, parent-child saved state and retained rejection/effect receipts.

## NEXT_HANDOFF
W49 and December remain OPEN. No Independent A1/A2, monthly closure, D audit or production acceptance credited.
Maintain separate source provenance, actual execution and later delivery states.

## BOUNDARY_CHECK
Only this new Horizon record is proposed.
No host code, SQLite/JSONL/hash chain, formal data, historical archive, frontend, Actions, dependency or scheduler change.

