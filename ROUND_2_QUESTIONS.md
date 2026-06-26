# DocSay: Round 2 Strategic & Technical Questions

With the MVP scope clearly defined (Next.js PWA, Azure OpenAI in Ireland, English only, Word/PDF export, flat monthly subscription), we now need to dive into the technical execution and operational details. 

Please provide your answers below:

### 1. Authentication & Identity
How will veterinarians sign into the app? Will we use a simple email/password approach (using a service like Supabase or Auth0), or do we need to support Single Sign-On (SSO) for larger clinic networks?

Genral project approach is to write as less code as possible and to rely on external providers if they have good reputation.
I n the beggining we will provide one account per one Vet,they subscribe with email and password. We can introduce social logins later.

### 2. Database & Storage
We need to store user accounts, subscription status, and audit logs (but NOT the clinical notes themselves, per our zero-retention policy). Which database should we use (e.g., PostgreSQL, MongoDB)? Will this database also be hosted in Azure Ireland to keep everything in one cloud provider?
PostgreSql; one cloud provider. Do not use multycloud approach
Check if it makes sence to use AWS.

### 3. Audio Capture Strategy (PWA)
For the PWA, reliable audio capture across iOS Safari and Android Chrome can be tricky. Are we going to rely on standard HTML5 MediaRecorder APIs, or should we look into specialized libraries to ensure we don't lose audio if the browser tab goes to the background?
MVP should use standard APIs

### 4. Export Formatting Details
When exporting the SOAP notes to Word, Excel, or PDF, what specific formatting is required? Will the user be able to customize the document header with their clinic's name and logo, or will it be a plain text export for the MVP?
We will provide one template in MVP, no customization as MVP is to help with data capture no sharing steps. Later we will introduce headers/modifications and a sharing/print out options.

### 5. Payment & Subscription Gateway
To handle the flat monthly subscription (and manage EU VAT compliance), is Stripe our preferred payment provider, or do you have another service in mind?
Start with Stripe

### 6. Data Retention Policy for Audit Logs
We agreed to immediately delete audio and clinical transcripts. However, how long should we keep the *audit logs* (e.g., "Dr. Smith generated a note at 10:00 AM") for legal and security purposes? Is 30 days enough, or do we need 1-7 years for compliance?
Check online 

### 7. LLM Prompt Management
How will we manage the AI prompts that generate the SOAP notes? Should they be hardcoded in the Python backend, or stored in the database so we can tweak and improve them without needing to deploy new code?
Stored in the DB

### 8. Handling Interruptions
If a veterinarian is doing an ambient recording on their phone and a phone call comes in, the OS will likely pause or stop the microphone. How should the app handle this? Should it auto-save the audio chunk and allow them to "resume" a new recording for the same session?
Yes autosave and resume; there should be an option to pause the recording.
Also there should be an option to merge multiple transcribtions into one Session
Session with an animal is the core unit of operations. One session may hold multiple transcribtions and one Animal may have multiple sessions

### 9. Pilot Acquisition Strategy
What is the plan to acquire the target of 50 veterinarians for our pilot? Will this be done through direct personal outreach, veterinary conferences in Ireland, or online marketing?
Online marketing; cold emails, linkedin, vet professional groups. This is a topic for later research for you.

### 10. Error Tracking & Monitoring
To ensure the app is stable, we need error tracking (like Sentry). How strict do we need to be with "data scrubbing" to ensure that if the app crashes, no patient names or sensitive clinical data are accidentally sent to our crash logs?
The app should not log any data that could be used to identify a patient or a veterinarian. No PII should be logged.
