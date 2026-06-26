# DocSay: Round 3 Strategic & Technical Questions

We have finalized the core MVP architecture: a Next.js PWA, Python Backend, PostgreSQL, Stripe billing, and a Single-Cloud approach using Azure (which gives us native OpenAI access with EU Data Residency). The core data model is built around a `Session` (tied to an animal) that can hold multiple `Transcriptions`.

Please provide answers to the next 20 questions to drill down into the final technical, UI, and operational specifics before we start building.

### Database & Auth Providers
1. **PostgreSQL & Auth Provider:** You mentioned Supabase or Auth0 for simple Email/Password auth. Supabase natively uses AWS under the hood for its hosted service. If we want a strict "Single Cloud (Azure)" architecture, should we use Azure Database for PostgreSQL + Auth0, or are you okay with the Auth/DB living on Supabase (AWS EU) while the backend and AI live on Azure?
A simple auth script or library that stores data in our Postgre db
2. **Audit Log Details:** What specific events must be stored in the PostgreSQL audit log? (e.g., "User logged in", "Session started", "Note exported").
all events executed by users plus errors
3. **Data Scrubbing:** To ensure absolutely no PII in error tracking (e.g., Sentry), do we have a strict policy to never log free-text from transcripts, and only log system IDs/error codes?
We need to store free text from transcribtions to process them in LLM for soap generation. Don't store it in Sentry.

### UI & PWA Experience
4. **UI Component Library:** Since we are using Next.js, what UI framework should we use to build the app quickly? (e.g., Tailwind CSS with shadcn/ui, MUI, or Bootstrap?)
Tailwind CSS 
5. **Session/Transcription UX:** If a user pauses a session and resumes later, does the UI show them multiple separate audio clips that get sent to the AI at once, or does the AI summarize each clip individually and append it to the draft?
One session multiple audio clips
6. **Auto-Save/Offline:** If the user loses internet connectivity while recording in the PWA, should we attempt to cache the audio blob locally in the browser (IndexedDB) until they reconnect?
there should be an option to upload audio directly
7. **Export Template Format:** For the MVP Word/PDF export, what exact layout do you want? (e.g., "Subjective" header, bullet points, "Objective" header, etc.). Should it just match a standard SOAP format?
Standard Soap format
do a research on what information is usually put on VET form and build a list of fields based on it.
8. **Animal Identifiers:** In a Session, how does the user identify the animal without integrating with a PIMS? Do they manually type the "Animal Name / ID" at the start of the session?
Yes the Vet can type animal Id or name a combination of these variables becomes and identifier

### LLM & Prompts
9. **Prompt Context:** Does the AI prompt need to know the animal's species (e.g., Dog vs. Cat vs. Horse) to accurately generate the SOAP note, or will it infer this entirely from the audio?
infer from audio
10. **Prompt Management UI:** Since prompts are stored in the DB, do we need to build a simple Admin Dashboard to tweak these prompts, or will a developer update them manually via SQL for the MVP?
minimal ui
11. **Clinical Fallback UX:** When the AI explicitly flags an ambiguous dosage, how does the user resolve it? (e.g., A red highlight in the text editor that they must manually type over before the "Export" button unlocks?)
a red highlight where they need to edit

### Billing & Onboarding
12. **Stripe Integration Flow:** Will users sign up, immediately hit a Stripe Checkout page, and only get access *after* subscribing, or is there a free trial period (e.g., 14 days)?
Trial will be available only by direct invitation; on page registration is through Stripe Checkout
13. **Fair Use Policy:** Although it's a flat monthly subscription, is there a soft limit on the number of hours a vet can record per month to prevent our Azure OpenAI API costs from spiraling?
we will calculate it based on processing fees; the totoal cost of resources doctor uses can't go other 40$ on 50$ subscribtion
14. **Self-Serve Onboarding:** Do we need a tutorial overlay or wizard to teach vets how to enable microphone permissions in their browser, since PWA audio permissions can be tricky?
for now no
15. **Landing Page:** Do we need a marketing landing page (docsay.com) built into this Next.js app, or will the app just live at `app.docsay.com` with a separate marketing site elsewhere?
we need a marketing page explaining app benefits

### Operations & Launch
16. **Azure OpenAI Application:** Microsoft requires a manual application process to approve Zero Data Retention policies for Azure OpenAI. Who will be responsible for creating the Azure Tenant and submitting this legal request?
Can we get away without it for MVP?
17. **Domain Name:** Have you purchased a domain name for DocSay yet? If so, what is it? Docsay.eu
18. **Transactional Emails:** Do we need to send automated emails (e.g., "Welcome to DocSay", "Reset Password")? If so, should we use Resend or SendGrid?
I'd prefer to send them from cloud infra
19. **Feedback Loop:** How will pilot users report bad AI outputs or bugs? Should we put a simple "Report Issue" button in the app?
A section for user leaving comments on their home page
20. **Target Timeline:** What is the target date to get the first private alpha version into the hands of the 50 pilot users?
As soon as possible