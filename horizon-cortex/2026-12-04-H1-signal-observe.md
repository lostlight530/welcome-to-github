# horizon-cortex H1 — 2026-12-04 / principal and retry effect identity

## CORTEX_RUN_HEADER
Cortex: horizon-cortex
Host Repository: welcome-to-github
Task ID: H1
Canonical Identity: welcome/horizon/H1
Cadence: Daily
Loop Stage: Observe
Logical Date: 2026-12-04
Logical Timezone: Asia/Shanghai
Agent: Codex / GPT_NATIVE / HUMAN_REQUESTED
Record Provenance: HUMAN_AUTHORIZED_SUBSTITUTE
Base Main SHA: c760ab18c4aba49ebcba4fcca37f3ade16859e28
Run Identity: welcome-to-github/H1/20261204/mcp-principal-retry-source-review
Source Identity: openai/openai-agents-python PR6403 / PR6404
Source Authority For Claim: PRIMARY_DOCUMENTATION_NOT_RUNTIME
Independent Verification: SELECTED_PATCH_REVIEW / SDK_NOT_EXECUTED
Host Applicability: UNKNOWN / NO_HOST_ADOPTION
Evidence Class: EXTERNAL_MECHANISM_DOCUMENTATION
Local Incident Evidence: NOT_ESTABLISHED
Evidence Upgrade Basis: NEW_DOCUMENTATION_OBJECTS / SINGLE_PUBLISHER
Original Execution Status: BOUNDED_SOURCE_REVIEW_EXECUTED
Current Path Status: CANDIDATE_AT_AUTHORING
Task Status: PARTIAL_SOURCE_REVIEW
Host Repository Change: NO
Boundary Violation: NO

## INPUT_RECORD
Prior: [December3](2026-12-03-H1-signal-observe.md).
This advances sandbox terminal-status/identity questions to MCP principal/effect identity without importing source claims as local incidents.

## Research question

A handoff can change an agent label without changing the credential seen by the MCP server. A lost reply can trigger a second tool action without proving the first action failed. These are distinct authority and effect-identity obligations.

## EXTERNAL_SOURCE_RECORDS

- Source: OpenAI Agents Python, first-party documentation, not a newly executed SDK test.
- [Credential handoff clarification #6403](https://github.com/openai/openai-agents-python/pull/6403), commit ed34a51e2e57b80efa90161a9b7446a7de4919ac, 2026-12-04T04:12:59Z.
- [Retry effect clarification #6404](https://github.com/openai/openai-agents-python/pull/6404), commit 64a782fc1a22f5426959a085c0ed48d650208e42, 2026-12-04T04:12:55Z.
- Both changes target docs/mcp.md and belong to one publisher lineage.
- Source dates are Shanghai December4; the documented mechanisms need not have originated today.
- Evidence class: PRIMARY_DOCUMENTATION_PATCH; implementation and SDK runtime NOT_EXECUTED.

## SOURCE_OBSERVATIONS

1. A shared MCPServerStreamableHttp object with a fixed Authorization header sends the same credential across a handoff.
2. Separate instances may use the same URL while supplying separately verifiable credentials.
3. The server must verify each credential and authorize the requested tool/resource per call.
4. Unsigned agent-name metadata is a logging label, not an authorization principal.
5. Retry attempts default to zero in this documentation; -1 removes the retry limit.
6. A lost refund reply does not establish that the refund was not issued.
7. A stable idempotency key can help only if the receiving service enforces one effect per key.
8. The same key without receiver enforcement is not an exactly-once guarantee.
9. Backoff changes time spacing, not effect uniqueness or present permission.
10. A timeout is an observation boundary, not proof that remote processing has stopped.

## COUNTEREVIDENCE_AND_SCOPE

Separate client objects alone do not establish distinct authenticated principals if credentials alias the same authority. A server accepting unsigned labels would still lack the documented security boundary. Receiver deduplication may return a historical result while current permission has been revoked; authority and effect receipt must remain separate. No local deployment, credential disclosure, duplicate refund or production incident is established.

## EVIDENCE_DELTA

NEW_EVIDENCE: two newly inspected documentation changes, not two independent experiments.
CORRECTED_INTERPRETATION: changing an agent name does not itself change server-observed authentication.
UNCHANGED_BOUNDARY: documentation is not our SDK execution or host adoption.
NEW_COUNTEREVIDENCE: same credential under two labels; new retry identity after an already committed effect.
UNKNOWN_RETAINED: server enforcement, credential lifecycle, cancellation, real side effects and deployment population.
NEXT_RETEST_CONDITION: independently authorized pinned runtime with a controlled effect sink and observable principal/resource/idempotency receipts.

## BOUNDARY_CHECK

Only this new research record. No host code, runtime, formal data, archive, dependencies, credentials, Actions, schedule or frontend changes. W49 and December remain OPEN; no Independent A1/A2, D or closed-month credit.

## NEXT_HANDOFF
H2 requires this original record's actual merge and fresh main read; inspect contrary authentication and replay cases rather than repeat this source list.
