# H1 — 2026-12-06 / null is not exhaustion, diagnosis is not recovery

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-06
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 31c3120281235e8da11da4f2ddad11d1e9b69137
Run Identity: welcome-to-github/H1/20261206/null-diagnostics-cwd
Source Identity: OpenAI f5b9a6e + c2c518f + 1fe17da
Source Authority For Claim: PRIMARY_IMPLEMENTATION_AND_TEST_SOURCE
Independent Verification: SELECTED_PATCH_REVIEW / SDK_NOT_EXECUTED
Host Applicability: NOT_ASSESSED_FOR_ADOPTION / NO_HOST_CHANGE
Evidence Class: EXTERNAL_SOFTWARE_SOURCE
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: THREE_PATCHES_ONE_PUBLISHER / NO_RUNTIME_PROMOTION
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Task Status: PARTIAL_SOURCE_REVIEW / NO_EXTERNAL_RUNTIME
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
[Previous observation](2026-12-05-H1-signal-observe.md) concerned resume/copy/error boundaries.
Today's signal review distinguishes null-tail recovery, post-retry diagnostics and shell working-directory scope.

## EXTERNAL_SOURCE_RECORDS
- [SQLite null-tail change](https://github.com/openai/openai-agents-python/commit/f5b9a6e8a1efd5d8fe8f3407ac1bce84775ae158), committed 2026-12-05T19:47:34Z.
- [MCP stdio disconnect diagnostics](https://github.com/openai/openai-agents-python/commit/c2c518f991c0abe0df97289a05f2f6cf0d11a1e3), committed 2026-12-05T19:23:50Z.
- [Unix shell workspace entry](https://github.com/openai/openai-agents-python/commit/1fe17dafefd1e72bc99410cb6171d1c6e4cb97e0), committed 2026-12-05T17:19:10Z.
All three are one publisher lineage, not three independent replications. They fall on Dec06 Asia/Shanghai; commit time is not release or deployment time.
Selected implementation and test patches were actually fetched. External SDK, MCP subprocess, macOS sandbox and provider tests NOT_EXECUTED.

## RAW_SIGNAL_LOG
Source access and commit/test patch observations below; no execution credit from reading test code.

## SOURCE_OBSERVATIONS
1. SQLite pop now treats decoded JSON null as a skippable stored row, continuing to an older usable item rather than equating null with exhausted history.
2. Malformed JSON and a valid JSON null take different parse paths but both enter the declared skip policy; JSON validity alone does not establish an application message.
3. The added tests preserve false, zero, empty array and empty string instead of filtering all falsey values; this is a type/policy distinction, not proof those values satisfy every downstream message schema.
4. Partial-clear compaction tests inject a deterministic failure over real SQLite rows and compare restored history; test-source presence is not our execution of that rollback.
5. MCP stdio attaches a diagnostic note only after retries on closed/broken resource exceptions and re-raises the original exception.
6. Note addition is best-effort and deduplicated; failure to annotate must not replace the original error or cause.
7. The note that a process may have exited is diagnostic possibility, not a process-exit receipt, restart instruction or proof no tool effect occurred.
8. Unix workspace entry changes shell sequencing from a compound cd-and-command to an explicit failing-cd exit before the caller command list.
9. Declared tests exercise background commands, quoted workspace paths and failed cd; macOS-native sandbox tests are not Windows execution evidence.
10. A patch can improve null handling, diagnosis or cwd scope without establishing end-to-end recovery, safe retries, deployment uptake or host adoption.

## FAILURE_AND_COUNTEREVIDENCE
A syntactically valid value can be an invalid history sentinel. Conversely, a falsey item may be deliberately preserved by one storage API without being a valid tool/message input elsewhere.
Correct diagnostics can coexist with an unknown remote effect; cwd repair can coexist with a command that escapes by another authorized path. Neither source provides universal containment or exactly-once evidence.
No host adoption is proposed.

## EVIDENCE_DELTA
NEW_EVIDENCE: three pinned source/test changes newer than the previous observation.
CORRECTED_INTERPRETATION: JSON null, empty history and falsey item are distinct; annotation is not recovery; working directory is not an authorization boundary.
UNCHANGED_BOUNDARY: implementation/test source is not our external SDK execution or host adoption.
NEW_COUNTEREVIDENCE: false/0/[]/empty-string controls; diagnostics after a possible unknown effect; background shell sequencing.
UNKNOWN_RETAINED: release uptake, affected deployments, complete retry traces and provider variants.
NEXT_RETEST_CONDITION: pinned SDK and legal platform/environment, typed null-tail and partial-clear controls, exact exception/effect identity and cwd traces.

## BOUNDARY_CHECK
No host code, frontend, archive, data, dependency, Action or schedule changes.

## NEXT_HANDOFF
H2 requires this original H1 PR merged and freshly read from main. W49 settlement and November monthly receipts remain separate; no periodic completion credit from this Daily.
