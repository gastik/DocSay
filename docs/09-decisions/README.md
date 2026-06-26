# Architecture Decision Records

## What belongs here

- One Markdown file per durable product or technical decision.
- Decision context, considered options, outcome, rationale, consequences, and status.
- Links to requirements, evidence, and superseding decisions.
- Files named with a sequence and short title, for example `0001-audio-transport.md`.

## Example content

Candidate early decision records:

- `0001-first-release-workflow.md`: live ambient capture versus explicit post-consultation dictation.
- `0002-audio-transport.md`: WebSocket, WebRTC, or chunked upload.
- `0003-backend-framework.md`: evaluated Python framework and runtime model.
- `0004-frontend-toolchain.md`: CoffeeScript compiler, UI framework, bundler, and browser targets.
- `0005-model-provider-boundary.md`: provider abstraction and data-processing constraints.

Example statuses: Proposed, Accepted, Rejected, Superseded, and Deprecated.

## Questions to answer

- Which decisions require a record?
- Who may propose, approve, reject, or supersede a decision?
- What statuses will be used?
- How are decision numbers assigned?
- When must decisions be revisited?
