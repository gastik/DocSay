# DocSay MVP - Handoff & AI Guidance

This document serves as a persistent record of the project's current state, key architectural decisions made during previous sessions, and strict guidance for the next AI assistant on how to safely resume development.

## 1. Current Project Status
The codebase scaffolding for the DocSay MVP is **complete**. 
- **Frontend (`/frontend`):** Next.js (App Router) with Tailwind CSS. Includes the Marketing Landing Page, Auth flows (Login/Register/Forgot Password), an Audio Recorder interface with a 50MB direct upload fallback, and a SOAP Note Editor that highlights ambiguous medication dosages in red.
- **Backend (`/backend`):** Python FastAPI using `asyncpg` for raw asynchronous SQL execution. Includes the Auth router (JWT in HttpOnly cookies), Stripe billing webhooks, and an Audio processing router.
- **Database:** PostgreSQL schema is defined (`schema.sql`) including users, sessions, audio_chunks, transcriptions, and generated_notes.
- **AI Pipeline (`pipeline.py`):** A background task orchestrator that transcodes audio, runs it through Azure Speech Services, generates SOAP notes via Azure OpenAI (`gpt-4o-mini`), and rigorously tracks the $40 fair-use cost limit per user.

## 2. Chat History & Key Architectural Decisions
The following constraints and rules were firmly established by the user. **DO NOT deviate from these decisions:**
*   **Architecture Strategy:** "General project approach is to write as less code as possible and to rely on external providers if they have a good reputation."
*   **Stack:** Next.js (TypeScript) + Python Backend (FastAPI, No ORM / Raw SQL) + PostgreSQL + Stripe (Billing).
*   **Cloud Provider:** Exclusively **Azure** ("Single Cloud rule").
*   **AI Models:** Default to `gpt-4o-mini` via Azure OpenAI. Azure Speech Services for STT.
*   **Privacy:** No PII logged. Free-text is stored for generation but never sent to error trackers. EU Data compliance is mandatory.
*   **Audio Handling:** Backend handles transcoding. Audio is temporarily saved to disk with a DB reference (`audio_chunks`), processed, and then immediately deleted. 50MB upload limit.
*   **Auth & Billing:** Standard email/password (JWT cookies) + Password reset flow. Automatic Stripe webhooks for a $50 flat monthly subscription. Strict $40 max API cost enforcement per user.
*   **Export:** White-labeled Word document export for the generated SOAP notes.
*   **Environments:** "Right to prod for MVP" (no separate staging environment). Deployment target is **Azure Container Apps**.

## 3. AI Guidance: How to Continue
When the user returns to resume work, the incoming AI assistant MUST follow these steps in order:

1. **Acknowledge Context:** Read this `HANDOFF.md` document and the `walkthrough.md` artifact to instantly understand the system architecture.
2. **Infrastructure Setup (Step 3):** The immediate next priority is wiring up real API keys. Guide the user to provide or set up:
   - Stripe Secret Keys and Subscription Price ID
   - Azure PostgreSQL connection string
   - Azure Speech Service Keys
   - Azure OpenAI Keys & Endpoint
3. **Environment Configuration:** Inject these keys into the backend `.env` file and verify the database connection. Execute `backend/schema.sql` against the real Azure DB.
4. **Dockerization (Step 4):** Write the `Dockerfile` for the Next.js frontend and the `Dockerfile` for the FastAPI backend.
5. **Deployment:** Generate the necessary deployment scripts (Azure CLI or GitHub Actions) to push the containers to **Azure Container Apps**.
6. **End-to-End Testing:** Conduct a live test of the full loop: Register -> Start Subscription -> Audio Upload -> STT -> LLM -> Word Export.
