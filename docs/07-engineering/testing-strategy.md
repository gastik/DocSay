# Testing Strategy

## What belongs here

- Test levels, ownership, tools, environments, fixtures, and coverage expectations.
- Unit, contract, integration, end-to-end, performance, security, and clinical validation plans.
- Audio test corpus and deterministic model-testing approach.
- Release gates and defect-severity policy.

## Example content

| Level | Example coverage |
| --- | --- |
| Unit | State transitions, note validation, authorization policies, unit normalization |
| Contract | Python API schemas, streaming event ordering, provider adapter behavior |
| Integration | Database migrations, object storage, identity provider, sandbox PIMS |
| End-to-end | Select animal, record, transcribe, edit, approve, and export |
| Clinical evaluation | Negation, dosage, omissions, unsupported statements, wrong-patient scenarios |
| Resilience | Provider timeout, packet loss, reconnect, duplicate event, partial outage |

**Example release blocker:** Any reproducible path that exports a note without explicit approval, assigns it to the wrong animal, or changes an ambiguous medication value silently.

## Questions to answer

- Which behaviors carry enough risk to require end-to-end tests?
- How will audio devices, noise, packet loss, and interruptions be simulated?
- How are external AI and practice-system dependencies isolated in tests?
- Which tests use real providers?
- What performance and reliability targets must be load-tested?
- How are nondeterministic outputs evaluated consistently?
- What defects block a pilot or release?
