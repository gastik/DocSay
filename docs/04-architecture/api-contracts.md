# API Contracts

## What belongs here

- HTTP, streaming, event, and integration API conventions.
- Endpoint or message contracts, schemas, authentication, errors, and idempotency.
- Versioning, compatibility, pagination, limits, and generated documentation rules.
- Example interactions after the architecture is selected.

## Example content

```text
POST /v1/encounters/{encounter_id}/recording-sessions
Authorization: Bearer <token>
Idempotency-Key: <unique-key>

201 Created
{
  "session_id": "rec_123",
  "state": "ready",
  "stream_url": "...",
  "expires_at": "..."
}
```

Example event envelope fields: `event_id`, `session_id`, `sequence`, `type`, `occurred_at`, `correlation_id`, and typed `payload`.

Example error fields: stable `code`, user-safe `message`, `correlation_id`, and optional field-level `details`. Contracts must not expose provider errors or sensitive content directly.

## Questions to answer

- Which protocol is used for real-time audio and events?
- Which operations are synchronous or asynchronous?
- How are authentication and tenant context supplied?
- What are the standard error and correlation formats?
- How are retries and duplicate operations handled?
- How will contracts be validated between Python and CoffeeScript?
- What compatibility policy applies to clients and integrations?
