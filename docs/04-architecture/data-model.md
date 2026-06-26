# Data Model

## What belongs here

- Core entities, relationships, ownership, and lifecycle.
- Schemas for practices, users, clients, animals, encounters, audio, transcripts, and generated artifacts.
- Identifiers, versioning, provenance, validation, and audit fields.
- Classification, retention, deletion, and tenancy rules.

## Example content

| Entity | Example key fields | Important rule |
| --- | --- | --- |
| Practice | `id`, `name`, `region`, `settings` | Tenant root for authorization and retention. |
| User | `id`, `practice_id`, `role`, `status` | Role does not replace per-object tenant checks. |
| Animal | `id`, `practice_id`, `external_id`, `name`, `species` | External identity source and last synchronization are recorded. |
| Encounter | `id`, `animal_id`, `clinician_id`, `status`, timestamps | Cannot be approved without a confirmed animal and clinician. |
| TranscriptRevision | segments, confidence, provider version, timestamps | Original evidence and later corrections remain distinguishable. |
| NoteRevision | structured sections, source revision, model and prompt versions | Every generated statement is traceable to the generation event. |
| Approval | note revision, approver, time | Immutable audit evidence; corrections produce a new revision. |

## Questions to answer

- What is the source of truth for each entity?
- How are animals linked to owners and encounters?
- How is the correct patient identity confirmed?
- Which data is structured versus free text?
- How are transcript and generated-note revisions represented?
- What provenance must be retained for AI-generated content?
- How are tenant isolation and deletion cascades enforced?
