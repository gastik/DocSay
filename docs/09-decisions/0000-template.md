# Decision: Short Title

## What belongs here

- Status and date.
- The problem and constraints.
- Options considered with evidence and tradeoffs.
- The selected option and rationale.
- Positive and negative consequences.
- Follow-up actions and conditions for revisiting the decision.

## Example content

**Status:** Proposed  
**Date:** YYYY-MM-DD  
**Owners:** Product owner, technical lead, or other required approvers

**Context:** The product needs low-latency audio transport from supported browsers while preserving authentication, reconnect behavior, and observable delivery.

**Options:** WebSocket, WebRTC, and chunked HTTP upload. Compare browser support, operational complexity, latency, packet handling, security, and provider compatibility.

**Decision:** State the selected option only after evidence and approval.

**Consequences:** Record benefits, costs, new failure modes, migration constraints, and follow-up work.

**Revisit when:** A key browser target, latency requirement, network environment, or provider constraint changes.

## Questions to answer

- What decision must be made?
- Why is it needed now?
- Which constraints and quality attributes matter?
- What credible alternatives exist?
- What evidence supports each alternative?
- Who approves the decision?
- What consequences and new risks does it create?
- What would cause it to be reconsidered?
