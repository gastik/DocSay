# Security and Threat Model

## What belongs here

- Assets, trust boundaries, actors, entry points, and data flows.
- Threats involving audio, records, accounts, integrations, models, and prompts.
- Required preventive, detective, and recovery controls.
- Authentication, authorization, encryption, secrets, and audit strategy.
- Security assumptions and accepted risks.

## Example content

| Threat | Boundary or asset | Example control |
| --- | --- | --- |
| User accesses another practice’s encounter | Tenant data boundary | Server-side tenant authorization on every object lookup plus isolation tests. |
| Stolen session exports a record | User account | Short-lived session, role checks, audit event, and risk-based reauthentication. |
| Transcript contains prompt-injection text | Model boundary | Treat transcripts as untrusted data, constrain tools, and authorize actions outside the model. |
| Sensitive text appears in logs | Observability pipeline | Structured allowlisted fields, redaction, restricted access, and retention limits. |

**Example assets:** raw audio, transcripts, clinical notes, client identity, animal identity, credentials, prompts, model responses, and audit records.

## Questions to answer

- What are the most sensitive assets?
- How are practices, users, roles, and patients isolated?
- How will users authenticate during hands-free use?
- Which actions require reauthentication or confirmation?
- How are audio and records encrypted in transit and at rest?
- How are prompt injection and malicious record content handled?
- Which events must be audited?
- What is the vulnerability disclosure and incident response process?
