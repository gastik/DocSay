# Risk Register

## What belongs here

- Product, clinical, privacy, security, technical, commercial, and delivery risks.
- Probability, impact, owner, mitigation, contingency, indicators, and status.
- Links to decisions, incidents, and evidence.

## Example content

| ID | Risk | Probability | Impact | Owner | Example mitigation | Trigger |
| --- | --- | --- | --- | --- | --- | --- |
| R-001 | Critical terms are transcribed incorrectly in noisy rooms | High | High | AI lead | Representative audio evaluation and mandatory clinical review | Critical-term error exceeds pilot threshold. |
| R-002 | Recording consent is invalid in the pilot jurisdiction | Medium | Critical | Compliance owner | Jurisdiction review, explicit workflow, and auditable consent state | Pilot market or recording behavior changes. |
| R-003 | PIMS APIs cannot support reliable write-back | Medium | High | Integration lead | Validate API early and retain manual export fallback | Sandbox access or required endpoint is unavailable. |
| R-004 | CoffeeScript ecosystem limits maintainability | Medium | Medium | Technical lead | Validate supported compiler, framework, test, and dependency toolchain before build | Required package is unsupported or unmaintained. |
| R-005 | Provider cost makes the service uneconomic | Medium | High | Product owner | Measure cost per encounter and set usage budgets | Pilot cost exceeds target margin model. |

## Questions to answer

- What could make the product unsafe, unusable, illegal, unreliable, or uneconomic?
- Which assumptions have the highest combined probability and impact?
- Who owns each risk?
- What early indicators show a risk is materializing?
- Which mitigations must exist before a prototype or pilot?
- How often will the register be reviewed?
- What level of residual risk is acceptable and who accepts it?
