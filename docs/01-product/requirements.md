# Product Requirements

## What belongs here

- Functional requirements written as testable outcomes.
- Non-functional requirements such as latency, availability, accuracy, and usability.
- Priorities and release assignments.
- Acceptance criteria and links to supporting research.
- Dependencies and constraints.

## Example content

| ID | Priority | Example requirement | Example acceptance criterion |
| --- | --- | --- | --- |
| FR-001 | Must | The user can start and stop recording explicitly. | The interface displays an unambiguous recording state within 200 ms of the action. |
| FR-002 | Must | The system produces a structured draft note from an encounter transcript. | The draft includes configured note sections and marks missing information rather than inventing it. |
| FR-003 | Must | A clinician can edit and approve the draft before export. | Export remains disabled until the clinician performs the approval action. |
| NFR-001 | Must | Audio and generated records are isolated by practice. | Authorization tests cannot access data using credentials from another tenant. |
| NFR-002 | Should | The system provides timely feedback after dictation. | A draft begins appearing within the approved latency target under defined network conditions. |

## Questions to answer

- What are the critical user journeys?
- What latency feels acceptable in a spoken interaction?
- What transcription and extraction accuracy is required?
- Must the system work offline or under poor connectivity?
- What data retention and export functions are required?
- Which requirements are mandatory for a pilot?
- How will each requirement be tested?
