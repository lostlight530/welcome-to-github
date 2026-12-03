# Horizon H1 — 2026-12-02 / explicit decisions versus tool defaults

## CORTEX_RUN_HEADER
- Cortex: Horizon
- Host Repository: lostlight530/welcome-to-github
- Task ID: H1
- Canonical Task: welcome/horizon/H1
- Cadence: Daily
- Loop Stage: Observe
- Logical Date: 2026-12-02
- Logical Timezone: Asia/Shanghai
- Agent: Codex
- Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
- Original Execution Status: PARTIAL_SOURCE_REVIEW / upstream runtime NOT_EXECUTED
- Current Path Status: MERGED_ORIGINAL_RECORD / DOCUMENTARY_CORRECTION_2026-12-03

## INPUT_RECORD
- Source Identity: OpenAI Agents Python v0.26.2, PR6293, issue6072; one upstream lineage
- Source Authority For Claim: upstream source and release acceptance, not local effectiveness
- Independent Verification: source inspection by the same assistant; no independent runtime reproduction
- Host Applicability: UNVALIDATED / no host integration executed
- Evidence Upgrade Basis: selected merged source plus pinned release identity, not runtime validation

- Identity: welcome/horizon/H1, Asia/Shanghai 2026-12-02, Codex local research production
- Remote main at preflight: b29e7b97752013f9f394673fcc911403cf9f94e9
- Source cut: bounded release/PR/issue/changed-source inspection on December 2
- State: MATERIAL_RELEASE_DELTA / PARTIAL_SOURCE_REVIEW
- Delivery: LOCAL_CANDIDATE_NOT_MERGED, no cloud publish or host apply
- Prior: [Dec01 H1](2026-12-01-H1-signal-observe.md)

## Research question and changed judgment
Yesterday's selected SDK release was v0.26.1. Today's first three release listing contains v0.26.2, published on the Shanghai date December 2. This is SDK acceptance evidence, not a model release or a local host upgrade.

The release highlights default-approval changes losing earlier rejected calls. The merged patch separates exact call decisions from the default used for undecided calls. Source lookup prioritizes exact decision before default. One sticky/default operation must not silently erase a different call's exact denial.

## EXTERNAL_SOURCE_RECORDS
- Source ID: openai-agents-python-v0.26.2-approval-default
- URL: https://github.com/openai/openai-agents-python/pull/6293
- Evidence Tier: PRIMARY_SOFTWARE_SOURCE_SELECTED_DIFF
- External Evidence: exact-call decision is inspected before default; release and issue share publisher lineage
- Confidence: bounded source-level interpretation only
- Uncertainty: SDK runtime, providers, MCP effects, older readers and local integration NOT_EXECUTED

### Evidence and temporal identity
- [Release v0.26.2](https://github.com/openai/openai-agents-python/releases/tag/v0.26.2), published_at 2026-12-01T18:40:44Z, Shanghai 2026-12-02 02:40:44
- [PR6293](https://github.com/openai/openai-agents-python/pull/6293), merged f59a0893ecd23ce31efae9f258510031e7fea94d
- [Original report6072](https://github.com/openai/openai-agents-python/issues/6072), historical report date 2026-11-18, not today's incident
- Tag commit: 24c238d28c9910d78d6166a91ddb3cc3c3b2efd0

Same repository release, issue and PR are one upstream lineage, not three independent sources. The historical reporter's local reproduction and the maintainer's test totals are attributed reports, not this producer's executions.

## RAW_SIGNAL_LOG

### Source inspection and version boundary
Selected changed source: src/agents/run_context.py and src/agents/run_state.py.
Approval record now has approved/rejected call lists plus default_decision.
Ordinary snapshots can remain schema1.22; stored approval defaults or required handoff guardrails use1.26, including containing ancestors.
This is a conditional compatibility contract, not universal old-reader compatibility.

## Counterevidence
An ordinary run without saved defaults is not evidence that a guarded/default-bearing snapshot is safe for an older reader. A rejected earlier call and a newly undecided call are different authorization objects. An SDK source fix does not prove a provider, MCP server or external sink behaved correctly.

## NEXT_HANDOFF

### Retained unknowns and next step
External SDK wheel, nested-run execution, backward-reader matrix, real hosted MCP, production cancellation and local NEXUS integration NOT_EXECUTED.
No security severity, affected local deployment count or exploitation claim is established.
H2 formal dependency requires this original H1's actual merge and fresh main read; local draft existence does not satisfy it.
W49 and December remain OPEN. No Native Weekly/Monthly, Independent A1/A2 or D credit is created.

## BOUNDARY_CHECK
- Host Repository Change: NO
- Boundary Violation: NO
- Correction Date: 2026-12-03
- Correction Scope: expose the existing record's required fields and section identities, without rerunning or promoting its research.
- Original Delivery: [#1103](https://github.com/lostlight530/welcome-to-github/pull/1103), merged 2026-12-02T04:55:31Z, merge `19beacd402a6caba12002a3f8a6c80d192a2afee`.
- Historical pending/draft text above is author-time metadata. This correction does not fabricate the later orienter's dependency read or independently certify source truth.
