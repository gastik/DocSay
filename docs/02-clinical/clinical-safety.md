# Clinical Safety

## What belongs here

- Safety boundaries and prohibited behavior.
- Identified hazards, causes, mitigations, and residual risk.
- Human review and confirmation requirements.
- Handling of uncertainty, missing context, and conflicting information.
- Incident reporting and safety monitoring plans.

## Example content

| Hazard | Example cause | Possible harm | Example mitigation |
| --- | --- | --- | --- |
| Wrong animal record | Encounter remains selected from a previous visit | Incorrect history or treatment recorded | Show animal identity throughout recording and require confirmation before export. |
| Negation lost | “No vomiting” transcribed as “vomiting” | Misleading clinical record | Highlight uncertain clinical statements and require review against transcript. |
| Dosage altered | Speech recognition confuses unit or decimal | Medication error | Never silently normalize ambiguous doses; display source phrase and require confirmation. |
| Unsupported advice trusted | Model presents a suggestion as fact | Inappropriate clinical decision | Prohibit autonomous diagnosis or prescribing in the initial scope and clearly label drafts. |

**Example safety invariant:** No AI-generated clinical text becomes part of the final record without an authenticated clinician’s explicit approval.

## Questions to answer

- Is the assistant allowed to suggest diagnoses, triage, treatments, or dosages?
- Which actions always require explicit clinician confirmation?
- How must uncertainty be communicated?
- What errors could harm an animal, client, or clinician?
- How are incorrect transcripts or animal identities detected?
- What should happen if the system fails mid-consultation?
- Who has authority to approve the safety model?
