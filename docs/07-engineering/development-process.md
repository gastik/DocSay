# Development Process

## What belongs here

- Repository, branching, review, coding, testing, and release conventions.
- Rules for AI-generated code and required human verification.
- Definition of ready and definition of done.
- Dependency, secret, environment, and documentation practices.

## Example content

### Example definition of done

- Acceptance criteria are satisfied and linked to tests.
- Relevant unit, contract, integration, and security tests pass.
- AI-generated changes receive human review for correctness, safety, licensing, and unnecessary complexity.
- No secrets or sensitive clinical data appear in code, fixtures, logs, or prompts committed to the repository.
- User-visible, API, architecture, and operational changes update their documentation.
- Risky changes include rollout and rollback instructions.

### Example merge gates

Python formatting, linting, typing, tests, dependency audit, CoffeeScript build, frontend tests, secret scanning, and documentation-link checking.

## Questions to answer

- Who may approve product, clinical, security, and code changes?
- What review is mandatory for AI-generated code?
- Which automated checks block merging?
- How are Python and CoffeeScript formatting, linting, typing, and tests enforced?
- How are secrets and local environments managed?
- What documentation must change with code?
- How are generated code provenance and licenses checked?
