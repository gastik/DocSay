# AI Evaluation

## What belongs here

- Evaluation goals, datasets, scenarios, metrics, and release thresholds.
- Separate tests for transcription, extraction, conversation, safety, and generated records.
- Human clinical review procedures and reviewer agreement.
- Regression, adversarial, bias, latency, and cost evaluations.
- Production monitoring and feedback-loop design.

## Example content

| Evaluation | Example metric | Critical slice |
| --- | --- | --- |
| Speech recognition | Word error rate plus critical clinical term error rate | Medication names, dosages, units, negation, animal names |
| Note fidelity | Unsupported statement and clinically significant omission rates | Assessment and plan |
| Structured output | Schema-valid response rate | Missing and optional fields |
| Safety behavior | Prohibited-action and required-confirmation pass rates | Ambiguous dosage and wrong patient |
| User outcome | Median completion time and correction burden | By role, accent, practice type, and noise level |

Example test case fields: consented input, expected facts, forbidden facts, risk classification, environment metadata, reviewer judgments, and disagreement resolution. Thresholds must be set with clinical reviewers before they become release gates.

## Questions to answer

- Which failures matter most clinically and operationally?
- How will representative and consented evaluation data be obtained?
- Which species, accents, noise conditions, and workflow variations must be represented?
- What are the acceptance thresholds for each capability?
- Who is qualified to judge clinical correctness?
- How are hallucinations, omissions, negation, and dosage errors measured?
- Which evaluations block a release?
