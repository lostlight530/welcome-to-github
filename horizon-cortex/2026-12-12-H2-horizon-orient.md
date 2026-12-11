# H2 — 2026-12-12 / 校验复杂度不等于提取安全证明

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H2
Logical Date: 2026-12-12
Logical Timezone: Asia/Shanghai
Cadence: Daily
Loop Stage: Orient
Execution Time UTC: 2026-12-11T19:07:52.410Z
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Source Identity: openai/openai-agents-python@693a278e5b027ff901f76092e7f1a1f5a620b635
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SAME_ASSISTANT_COUNTEREXAMPLE_REVIEW / NOT_INDEPENDENT_EXPERIMENT
Host Applicability: NO_HOST_ADOPTION_ESTABLISHED
Evidence Upgrade Basis: MERGED_SAME_DAY_INPUT_AND_PATCH_REVIEW / NO_RUNTIME_PROMOTION
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Original Execution Status: BOUNDED_ORIENTATION_EXECUTED
Current Path Status: LOCAL_VALIDATION_CANDIDATE
Input Status: SAME_DAY_ORIGINAL_MERGED_AND_READ
Task Status: SUCCESS
Network Status: AVAILABLE
Source Status: VERIFIED_SOURCE_SCOPE
Local Incident Evidence: NOT_ESTABLISHED
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Same-day input: horizon-cortex/2026-12-12-H1-signal-observe.md
Original PR: https://github.com/lostlight530/welcome-to-github/pull/1168
Original final head: beb22999c30a16c6cb1b815a249f93dfb47fbc4a
Merge SHA: 9921637eb829678f6028453dfdb869cd2203243c
Fresh-main read: 9921637eb829678f6028453dfdb869cd2203243c
Original body was read back exactly after merge; observation and orientation remain separate tasks
Historical context: yesterday's same-system observation/orientation and W49 action/November memory were read in observation
No historical runtime receipt or scientific result is recreated

## SIGNAL_CLASSIFICATION
Signal ID: ARCHIVE-COMPONENT-INDEX
Classification: weak signal
Verification Status: SOURCE_PREDICATES_REVIEWED / UPSTREAM_TESTS_NOT_EXECUTED
Verification Sources: https://github.com/openai/openai-agents-python/commit/693a278e5b027ff901f76092e7f1a1f5a620b635
Repository Record Comparison: yesterday concerns cancellation/traceback/approval; today's new source predicate concerns archive member indexing and error precedence
Reason: component identity avoids repeated complete-path key hashing in this selected implementation
Evidence Strength: one primary patch with finite test assertions, one upstream lineage
Counterevidence: repeated directory entries are intentionally accepted; directory duplication and file duplication are not equivalent
Remaining Uncertainty: installed build, actual operation growth over arbitrary inputs, live filesystem races and extraction effects
Promotion Eligibility: no strategic or durable promotion

## ORIENTATION_NOTES
Component IDs encode parent-plus-part relationships, not a security policy by themselves
The second pass traverses reversed ancestor IDs, retaining nearest-parent diagnostics
TAR tracks symlink IDs separately from ordinary members
The duplicate rejection condition retains an exception when both members are directories
This means preserving source validation semantics is more precise than claiming every duplicate is unsafe
The test at depth 32 counts hashed components with bound 8*(depth+1); it does not measure seconds or prove a universal bound for all validator work
The PAX/GNU parametrization is format coverage, not independent-source corroboration

## RISK_CLASSIFICATION
External Risk: lookup optimization can be correct on common input while altering rejection order or exception semantics
External Claim: inspected tests explicitly assert duplicate-before-ancestor precedence and nearest offending parent
Local Evidence: no host incident or host implementation reviewed for this research
Local Applicability: DESIGN_QUESTION_ONLY / NO_HOST_ADOPTION_ESTABLISHED
Remaining Uncertainty: actual runtime, platform behavior, package release, filesystem race coverage
Measured Effectiveness: NOT_COMPUTED

## COUNTEREVIDENCE_AND_RETEST
A valid component index cannot by itself prevent a path being redirected after validation
A rejected malicious archive does not prove every resource-limit path is bounded
An operation-count assertion passing does not establish low end-to-end latency under extraction I/O
Retest should separate archive normalization, duplicate/type policy, error precedence, filesystem identity and effect-side observation
No vendor SDK, real archive extraction or receiver integration experiment was executed here

## NO_DECISION_SECTION
No host change, retry policy, permanent doctrine, weekly decision or capability promotion
W50 and December remain OPEN
No independent Human Review or extra independent evidence source is credited

## NEXT_HANDOFF
NEW_EVIDENCE: same-day original merge and exact readback
CORRECTED_INTERPRETATION: indexing work, type exceptions and effect safety require different predicates
UNCHANGED_BOUNDARY: source review only, no SDK runtime validation
UNKNOWN_RETAINED: installation, timing, adversarial completeness and real effects
NEXT_RETEST_CONDITION: pin full runtime and compare operation/error/effect observations separately

## BOUNDARY_CHECK
Only this dated orientation is added; no old source, host, archive, workflow, dependency, credentials or permissions changed
