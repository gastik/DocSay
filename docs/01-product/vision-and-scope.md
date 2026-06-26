# Vision and Scope

## What belongs here

- Product vision and measurable desired outcomes.
- The primary user problem and value proposition.
- In-scope and out-of-scope capabilities for the first release.
- Product principles, constraints, and explicit non-goals.
- Criteria for validating the idea before full development.

## Product Vision & Problem Statement

**Vision:** Reduce the administrative burden of veterinary consultations in the EU by turning clinician speech into accurate, legally-compliant clinical documentation, eliminating after-hours charting burnout.

**The Problem:** EU veterinarians face severe time constraints due to manual typing. Existing AI tools are overwhelmingly US-centric, posing massive GDPR compliance risks (due to non-EU data hosting and audio retention) and often misunderstanding local accents or posology. 

## Scope (Ireland-First Release)

**First-release outcome:** An Irish veterinarian captures an exam via ambient recording or explicit dictation, reviews a structured AI-generated SOAP note draft, corrects it, and exports the approved text, completely secure in the knowledge that no data left the EU.

**In scope:** 
- **Ireland-First Target:** Optimized for Irish accents, local drug names, and local PIMS workflows (e.g., VetSCOPE, VetDrive).
- **100% GDPR Compliance:** All backend infrastructure and language models hosted strictly within EU data centers.
- **Privacy-by-Design:** Immediate deletion of audio files after transcription to minimize data retention risks.
- Audio capture via explicit dictation AND consented ambient capture during the exam.
- Transcription and AI SOAP-note structuring.
- Clinician review and correction UI.
- PIMS-independent text export (Word, Excel, PDF) and copy-paste capabilities targeting single-shop vets.
- Accessible via a Progressive Web App (PWA) optimized for mobile phones and clinic desktops.

**Out of scope:** autonomous diagnosis, treatment selection, prescribing, emergency triage, automated client communication, saving a record without clinician approval, and long-term storage of consultation audio. Expensive, proprietary bi-directional PIMS API integrations are explicitly out of scope for the first release.

## Success Measures

**Validation criteria:** Reaching a milestone of 50 active veterinarians using the app daily for their documentation, reducing their note-completion time without an increase in errors.

## Business Model (MVP)

- **Pricing:** Flat monthly subscription ($50/month) per veterinarian.
- **Fair Use Limit:** Hard limit of $40 in underlying API resource costs per doctor.
- **Onboarding:** Registration via Stripe Checkout. Free trials are available by direct invitation only.
- **Marketing:** A dedicated marketing page (docsay.eu) explaining the app's benefits will drive conversions.

## Open Questions
- Who owns product, clinical, and technical decisions?
- Which documents must be approved before implementation begins?
- What does “stage 0 complete” mean?
