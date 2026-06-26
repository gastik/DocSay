# System Architecture

## What belongs here

- System context, container, component, and deployment views.
- Responsibilities and boundaries of services and clients.
- End-to-end request, audio, and data flows.
- Key quality attributes and architectural constraints.
- Failure modes, scaling assumptions, and technology decisions.

## High-Level Architecture & Data Flow

DocSay leverages a modern Progressive Web App (PWA) frontend using Next.js and TypeScript, and a secure orchestrator backend (Python) that delegates heavy AI processing to GDPR-compliant commercial APIs hosted in EU data centers (e.g., Azure in Ireland).

**Core Request Flow:**
`Next.js PWA Client → Python Backend → Azure STT (Zero Retention EU) → Python Backend → Azure OpenAI LLM (Zero Retention EU) → Next.js UI`

### Component Responsibilities

*   **Next.js Client (Frontend PWA):**
    *   Optimized for mobile phones and clinic desktops, utilizing the standard HTML5 MediaRecorder API.
    *   Owns audio capture controls, visible consent state, playback, and the final review UI.
    *   Handles the PIMS-independent export workflow (Plain text/Word/PDF template).
    *   **Constraint:** Does not store clinical data locally between sessions, except for auto-saving audio chunks during an active, paused session.
*   **Python Backend & Database:**
    *   Acts as the secure orchestrator. Implements a custom, lightweight authentication script storing users directly in a PostgreSQL database.
    *   Stores AI prompts in PostgreSQL for dynamic updates without redeployment.
    *   Manages the Core Data Model: A **Session** (tied to an Animal Name/ID) containing multiple **Transcriptions**.
    *   **Constraint:** Enforces the "immediate deletion" rule, purging audio and transcript data from memory/disk as soon as the final SOAP note is exported.
*   **External AI Services & Cloud Infrastructure (Azure):**
    *   **Microsoft Azure** is the chosen provider (hosting Postgres, Python Backend, and Azure OpenAI) to maintain a single-cloud architecture. 
    *   MVP will use standard Azure OpenAI APIs. We acknowledge the default 30-day retention by Microsoft for abuse monitoring, delaying the formal Zero Data Retention application until post-MVP if needed.

### Quality Attributes & Constraints
*   **Data Sovereignty:** All processing must occur within the EU.
*   **Privacy-by-Design:** Data is purged at every step. Audio is deleted from STT providers immediately; prompts are deleted from LLM providers immediately.
*   **Vendor Independence:** The backend must treat external AI models as interchangeable dependencies.

## Open Questions

- What database will we use to store the tenant-scoped metadata and audit trails?
- How will offline capabilities and unstable connections be handled within the Next.js PWA?
