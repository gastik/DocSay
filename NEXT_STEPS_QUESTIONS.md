# DocSay: Next 10 Strategic Questions

To progress DocSay past the initial discovery and documentation phase, we need to make concrete decisions on the product's MVP (Minimum Viable Product), technical architecture, and market strategy. 

Please provide your answers directly in this document or in the chat, and I will review and incorporate them into our architecture and product documentation.

### 1. Core Use Case (Audio Capture Mode)
Will the first version focus *strictly* on explicit dictation (the veterinarian summarizes the notes into the microphone after the visit) or ambient capture (the app records the entire conversation during the exam and extracts the notes)?

I want to offer both functions as they serve the same purpose to lower the amount of paperwork that vets need to do. 

### 2. Audio Processing & Data Sovereignty
Since EU data sovereignty is our primary competitive wedge, will we process audio entirely on-device (client-side), or will we use a strictly EU-hosted cloud infrastructure (e.g., AWS/Azure in Ireland/Frankfurt) for speech-to-text?
Currrnet on device models are weak, i prefer to process the speech to text on an EU server, i would like your advice on the best way to handle this for privacy purposes.  

### 3. PIMS Integration (MVP Level)
For the initial pilot clinics, what is the absolute minimum viable integration? Will we rely entirely on the veterinarian copying and pasting the generated text, exporting a PDF/text file, or do we need minimal API hooks (like fetching the day's patient list)?

As we are targetting ireland the main PIMS systems are old  and there is little value of integration. As an MVP product we will concentrate on completing the documents and exporting them as word/excel/pds with an option to copy out pieces into any other software

### 4. Hardware & Environment
What devices will the primary persona (companion-animal veterinarians) use to record? Will DocSay be a mobile app (iOS/Android), a progressive web app (PWA) accessed on their phone, or a web app used on clinic desktops with external microphones?
Majority of people use mobile phones as their main device. A web page that can use device microphone to cpature audio both on pc and mobile with a PWA will do the job best. As simple  as we can go for MVP if software gets traction we will proceed with IOS and Andriod app.

### 5. LLM Provider Strategy
Which Large Language Model will we use for structuring the transcribed text into SOAP notes? To maintain strict GDPR compliance, are we considering open-source models hosted on our own EU servers (e.g., Llama 3, Mistral) or a compliant EU-hosted API (e.g., Azure OpenAI)?
Quality is of the essence and we will choose based on it Check how AzureOpenAI can be used with EU datacentres. Check how OpenAi quality compares against Opensource products. Original release will be hosted in Ireland.

### 6. Clinical Safeguards & Uncertainty
How should the system handle uncertainty or low-confidence transcriptions (e.g., unclear medication dosages or conflicting statements)? Should it explicitly flag these in the UI and block export until the veterinarian manually resolves them?
Explictly flag them and fall back on a human to make a choice. The ystem is a helper not the main descision maker.

### 7. Frontend Technology Stack
The original discovery document mentioned CoffeeScript for the frontend. Given the modern web ecosystem, are we strictly committed to CoffeeScript, or should we consider evaluating modern, widely supported alternatives (like TypeScript with React, Vue, or Svelte) to speed up development? typescript yes, vue and svelte no I had poor experience. NextJs as an option

### 8. Language & Localization
Will the MVP only support English (tuned for Irish/UK accents), or do we need to support other European languages from Day 1 to maximize the EU-first wedge strategy?
MVP english only

### 9. Pilot Program Success Criteria
What is the specific milestone for our first pilot? For example: "3 clinics using it daily for 2 weeks with an 80% acceptance rate of generated notes without major edits."
50 people using the app

### 10. Pricing & Business Model
How do we plan to monetize the MVP? Will it be a flat monthly subscription per veterinarian, a tiered plan based on the number of consultations/minutes recorded, or something else?
MVP will be a flat montly subscribtion to avoid confusion for user with minutes/records/tokens. This will evolve later.
