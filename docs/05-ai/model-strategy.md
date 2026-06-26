# Model and Provider Strategy

## What belongs here

- Required model capabilities for speech recognition, reasoning, generation, and speech synthesis.
- Candidate providers and evaluation criteria.
- Routing, fallback, cost, latency, privacy, and availability strategy.
- Model and prompt versioning and change-control process.

## Example content

| Capability | Evaluation criteria | Possible implementation boundary |
| --- | --- | --- |
| Transcription | Veterinary vocabulary, accents, noise, timestamps, streaming latency | Replaceable speech-provider adapter |
| Structured note generation | Factual consistency, omissions, negation, schema adherence, latency | Model call constrained by validated output schema |
| Deterministic validation | IDs, permissions, state changes, numeric and unit checks | Python application code, never delegated to a model |
| Speech synthesis | Intelligibility, interruption latency, regional voices, cost | Optional provider adapter |

**Example release record:** provider, model identifier, region, parameters, prompt version, evaluation-suite version, approval, deployment date, and rollback target.

## Questions to answer

- Which capabilities require a model and which should use deterministic code?
- What veterinary terminology accuracy is required?
- Are cloud models permitted for all intended data?
- What are the cost and latency budgets per encounter?
- Is provider or model fallback required?
- How will model updates be tested before release?
- What data may be used for improvement or fine-tuning?
