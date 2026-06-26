# DocSay MVP: Implementation Plan

The discovery and design phase (Stage 0) is complete. Based on the 30 questions answered, this plan outlines the architecture and execution steps to build the DocSay MVP.

## Proposed Architecture

### 1. Frontend (Next.js PWA)
- **Framework:** Next.js (TypeScript) + Tailwind CSS.
- **Audio Capture:** Standard HTML5 `MediaRecorder` API. Supports Pause/Resume.
- **Offline Fallback:** Manual audio file upload if live recording fails.
- **Export:** Generates Word/PDF using the standard veterinary SOAP template (Subjective, Objective, Assessment, Plan).

### 2. Backend (Python + PostgreSQL)
- **API Framework:** Fast, asynchronous Python backend (e.g., FastAPI).
- **Authentication:** Custom JWT or session-based auth storing credentials directly in PostgreSQL.
- **Database:** PostgreSQL hosted in Azure.
    - **Tables:** `Users`, `Sessions`, `Transcriptions`, `Prompts`, `AuditLogs`.
- **Billing:** Stripe Integration (Checkout + Subscription enforcement). Hard limit of $40 resource cost per user.

### 3. Cloud & AI (Azure/AWS)
- **Single Cloud:** All infrastructure (App Hosting, DB, AI) lives in Microsoft Azure (Ireland/EU) or potentially AWS.
- **STT & LLM:** Azure OpenAI Service and Azure Speech Services (or AWS Bedrock/Transcribe).
- **Privacy:** In-memory audio streaming. Free-text is never sent to Sentry (only system errors). 

## Proposed Changes / Execution Steps

### Phase 1: Repository Setup
#### [NEW] `/backend` (Python)
- Initialize Python project with `uv` or `pip`.
- Set up DB connection pooling to PostgreSQL.
- Create Auth, Stripe, and Azure/AWS AI adapter modules.

#### [NEW] `/frontend` (Next.js)
- Initialize Next.js PWA template with Tailwind CSS.
- Create the Login/Signup pages.
- Build the core "Session" recording UI with Pause/Resume and direct upload.

### Phase 2: Core Data Flow
- Implement the `MediaRecorder` hook in React.
- Stream audio from Frontend -> Backend -> STT Provider.
- Save transcription text to the database.
- Send combined transcriptions -> LLM -> Structured SOAP Note.

### Phase 3: Export & Polish
- Build the Word/PDF export utility using the researched `soap-template-fields.md`.
- Implement the visual "Red Flag" system for ambiguous AI outputs (e.g., dosages).
