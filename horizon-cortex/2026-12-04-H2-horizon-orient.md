# H2 Daily — 2026-12-04 / authority and effect evidence are separate

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H2
Canonical Identity: welcome/horizon/H2
Cadence: Daily
Loop Stage: Orient
Logical Date: 2026-12-04
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: 69db8791231d1101525717f8261c1d60632a10f6
Run Identity: welcome-to-github/H2/20261204/postmerge-mcp-counterevidence
Source Identity: openai/openai-agents-python PR6403 / PR6404
Source Authority For Claim: PRIMARY_DOCUMENTATION_NOT_RUNTIME
Independent Verification: POSTMERGE_FRESH_READ / COUNTEREVIDENCE_REVIEW / NO_SDK_EXECUTION
Host Applicability: UNKNOWN
Evidence Class: EXTERNAL_DOCUMENTARY_MECHANISM
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: DEPENDENCY_CUSTODY / NO_NEW_INDEPENDENT_PUBLISHER
Original Execution Status: BOUNDED_ORIENTATION_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Task Status: NO_HOST_DECISION / PARTIAL_SOURCE_REVIEW
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Same-day source record: [2026-12-04-H1-signal-observe.md](2026-12-04-H1-signal-observe.md)
Original same-day input: [#1115](https://github.com/lostlight530/welcome-to-github/pull/1115), final head de10a40939fe3c9201a596c9c90cb1578b4be3d3.
Actual merge e3e1edfb827534f55eb86e3537e3d2dffb1d446c, 2026-12-04T04:49:42Z.
Fresh main 69db8791231d1101525717f8261c1d60632a10f6 retained the complete owning input before this orientation began.
This is Native orientation, not ten-repository Independent A2.

## SIGNAL_CLASSIFICATION
[PR6403](https://github.com/openai/openai-agents-python/pull/6403) documents credential handling across handoffs.
[PR6404](https://github.com/openai/openai-agents-python/pull/6404) documents retries and repeatable effect requirements.
One upstream publisher, two documentation objects; no runtime, incident or release availability measured.

## ORIENTATION_NOTES
1. Distinct client instances may still authenticate as the same principal if their credentials alias the same server authority.
2. Distinct verified principals may still have overlapping resource permissions; separation does not prove least privilege.
3. An unsigned _meta label can be accurately logged and still be unsuitable as an authorization basis.
4. A receiver's idempotency receipt can describe an already completed historical effect without authorizing a fresh effect.
5. A lost reply can occur before or after remote commit; timeout alone cannot distinguish those histories.
6. Same idempotency key is useful only within the receiver's declared identity, retention and parameter-binding contract.
7. Expired deduplication state or changed arguments may invalidate a naive replay assumption; these cases were not executed here.
8. Disabling automatic retries avoids that retry path but does not itself reconcile an unknown prior effect.
9. Backoff caps constrain delay, not termination, absence of prior effects or scientific correctness.
10. Per-call authorization and effect-state reconciliation need separate receipts and authorities.

## Local Applicability
No local credential, MCP server, refund service, SDK dependency or NEXUS runtime changed.
No local incident, exploit severity, affected deployment population or effective mitigation rate established.
The same assistant's source review is not independent Human Review or upstream reproduction.

## Remaining Uncertainty
Receiver-side credential validation, resource authorization, key retention/binding, cancellation and authoritative effect readback remain UNKNOWN.
The current documentation patch does not prove all released SDK versions or hosted transports follow an observed runtime behavior.

## NO_DECISION_SECTION
NO_DECISION / NO_HOST_PROMOTION. Preserve distinct principal, permission, attempt, effect, observation and semantic-completion identities.

## EVIDENCE_DELTA
NEW_EVIDENCE: actual merged input custody and current-main retention.
CORRECTED_INTERPRETATION: client-object separation is not automatically principal or permission separation.
UNCHANGED_BOUNDARY: documentation != execution != host incident != validated defense.
NEW_COUNTEREVIDENCE: aliased credentials, lost reply after commit and stale deduplication scope.
UNKNOWN_RETAINED: deployment, present authorization, exact-once semantics and scientific validity.
NEXT_RETEST_CONDITION: authorized pinned receiver with distinct authority and effect-state controls.

## NEXT_HANDOFF
W49 and December remain OPEN; no D, Independent or natural-month FINAL credit.

## BOUNDARY_CHECK
Only this new orientation record; no runtime, formal data, archive, dependencies, permissions, Actions, scheduler or frontend change.
