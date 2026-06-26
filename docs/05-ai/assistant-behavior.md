# Assistant Behavior

## What belongs here

- The assistant’s role, capabilities, limits, tone, and interaction rules.
- Conversation states and supported intents.
- Rules for confirmation, clarification, uncertainty, correction, and refusal.
- Clinical safety boundaries and escalation behavior.
- Example conversations covering normal and difficult cases.

## Example content

### Candidate behavioral rules

- Identify generated notes as drafts until clinician approval.
- Do not infer a diagnosis, dosage, or negative finding that was not supported by the encounter input.
- Ask one short clarification when a critical value, unit, patient identity, or intended action is ambiguous.
- Repeat high-risk information in a compact confirmation: “Confirm meloxicam 0.5 mg/kg once daily?”
- Allow the user to say “stop,” “mute,” “undo,” and “what did you hear?” at any time.
- Prefer a visual draft over reading a long note aloud.

### Example interaction

**Veterinarian:** “Add meloxicam point five per kilo daily.”  
**Assistant:** “Which unit should I record for 0.5 per kilogram?”  
**Veterinarian:** “Milligrams.”  
**Assistant:** “Drafted: meloxicam 0.5 mg/kg once daily. Please confirm it in the note.”

## Questions to answer

- What may the assistant listen to, say, create, retrieve, and change?
- When must it ask for clarification?
- Which statements or actions require explicit confirmation?
- How should it handle ambiguous patient identity or clinical facts?
- How concise should spoken responses be?
- Can it act without being directly addressed?
- How can a user correct, undo, pause, mute, or stop it?
- What behavior is prohibited?
