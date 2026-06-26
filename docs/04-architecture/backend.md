# Python Backend Design

## What belongs here

- Python version, framework, package layout, and coding conventions.
- Domain boundaries, service interfaces, and background jobs.
- Authentication, configuration, dependency, and error-handling patterns.
- Persistence, migrations, observability, and test strategy.

## Example content

- Runtime: a supported Python version pinned for all environments.
- API layer: asynchronous endpoints for session control plus a streaming transport for audio events.
- Domain modules: identity, tenancy, encounters, transcription, note generation, approval, export, and audit.
- Provider adapters: interfaces around speech-to-text, language-model, text-to-speech, and PIMS vendors.
- Persistence rule: business services use explicit repositories or domain interfaces rather than vendor SDK objects.
- Quality gates: formatter, linter, static type checker, unit tests, contract tests, and migration checks.

These are examples of decisions to record; framework and tooling choices still require comparison and approval.

## Questions to answer

- Which Python framework will be used and why?
- Is the backend a modular monolith or multiple services?
- How will streaming audio and real-time responses be transported?
- Which tasks need queues or workers?
- How will dependencies and environments be managed?
- What testing and type-checking standards are required?
- What must be replaceable to avoid provider lock-in?
