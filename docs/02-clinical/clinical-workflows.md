# Clinical Workflows

## What belongs here

- Current and proposed workflows, step by step.
- Roles, handoffs, decisions, interruptions, and failure paths.
- Information captured before, during, and after an encounter.
- Differences among practice types and visit types.
- Workflow diagrams when they become useful.

## Hybrid Documentation Workflow

This workflow combines the speed of spoken dictation (or ambient capture) with AI-powered structuring to generate real-time SOAP notes. DocSay supports both ambient room capture and explicit dictation, providing flexibility for different practice styles.

### Post-Consultation Workflow

1. The veterinarian selects the animal and encounter in DocSay.
2. The interface displays the recording status.
3. **Capture Phase (Two Options):**
   - *Ambient:* The veterinarian records the entire exam conversation with the pet owner (requires client consent).
   - *Dictation:* The veterinarian dictates findings, assessment, and plan after the visit.
4. The system transcribes the audio and uses AI to extract and structure the information into a standard SOAP note draft.
5. The veterinarian compares the structured draft with the raw transcript, corrects any errors (especially dosages, negation, and species-specific terms), and confirms animal identity.
6. The veterinarian approves the note and exports it as Word, Excel, or PDF documents, or uses copy/paste. The system is intentionally PIMS-independent as many target clinics use legacy PIMS where integration offers little value.
7. The system records an audit trail of who approved the note and which AI versions produced it.

**Failure / Safety Paths:** 
- If the animal cannot be identified confidently, note generation may continue, but export is blocked until the clinician selects and confirms the animal.
- **AI as Helper, Not Decision Maker:** If a medication dosage is ambiguous or the medication name is unrecognized, the AI explicitly flags it visually for mandatory review. The system falls back on the human to make the choice, blocking export until resolved.

## Open Questions

- What happens during emergencies, interruptions, or multiple-animal visits?
- How are manual corrections fed back to improve the user's specific templates?
