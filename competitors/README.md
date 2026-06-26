# Competitor Research

Research date: 2026-06-22

This directory tracks products similar to DocSay. It is a discovery artifact, not a purchasing recommendation. Feature, security, usage, and accuracy statements are vendor claims unless an independent source is explicitly cited. Pricing changes frequently and must be rechecked before decisions are made.

## Products reviewed

| Product | Category | EU Data Residency | Public starting price observed | Integration model | Notable breadth |
| --- | --- | --- | --- | --- | --- |
| **Squako** | Veterinary AI scribe | **Guaranteed (Belgium)** | Contact for pricing | Tailored for EU workflows | Multilingual (FR, EN, NL), GDPR native |
| **Tandem Health** | Medical/Vet Scribe | **Guaranteed (EU MDR)** | Contact for pricing | Various | High regulatory compliance (MDR Class IIa) |
| [CoVet](covet.md) | Veterinary AI scribe and copilot | Unknown/US | Free tier; $45.83/month | PIMS export/integrations | Files/images, summaries, tasks |
| [Digitail](digitail.md) | PIMS with embedded AI | Yes | Quote required | Native PIMS | Full practice operations |
| [Scribenote](scribenote.md) | Veterinary AI scribe | Unknown/US | Free; Pro $79/month | Widget Mode | AI companions, templates |
| [VetRec](vetrec.md) | Veterinary AI scribe | Unknown/US | €89/month | One-click transfer | Multi-pet, templates |

*Note: US-based tools often process voice data on US servers, which poses a severe GDPR compliance risk for EU clinics.*

## Market-entry assessment

**Overall difficulty: Moderate-High — approximately 3.5/5 for an Ireland-first launch.**

By mid-2026, the global market is crowded, but the EU market remains highly defensible due to strict data protection laws. The primary barrier to entry is no longer deep software integration, but establishing absolute legal trust regarding GDPR and data sovereignty.

| Barrier | Difficulty | Why it matters |
| --- | --- | --- |
| GDPR & Data Sovereignty | Very High | In the EU, voice recordings are personal data. Processing them on non-EU servers (e.g., standard US AI APIs) is a massive legal liability for the clinic. Guaranteeing 100% EU hosting and immediate audio deletion is mandatory. |
| Clinical-quality evidence | High | Medication names, local posology, units, negation, and patient identity can create clinically significant record errors. |
| Local PIMS Integration | Medium | Ireland relies heavily on local PIMS like VetSCOPE and VetDrive. While deep API integration is hard, these clinics are often willing to accept a PIMS-independent tool (simple copy/paste) if it solves their GDPR and local accent requirements perfectly. |
| Distribution and trust | High | Established global vendors control the US market, but EU clinics buy on local trust and compliance guarantees. A "zero connections" startup can break through by being the safest legal option. |
| Price pressure | Medium | While US prices are dropping, EU clinics are often willing to pay a premium for guaranteed compliance and local support. |
| Defensibility | Very High | Defensibility in the EU requires proprietary workflow evidence tailored to local PIMS layouts, perfect understanding of regional accents, and airtight privacy-by-design infrastructure. |

### What makes entry feasible

- Start with one EU country, one language, one practice segment, and one sharply defined workflow.
- Avoid diagnosis, treatment recommendation, prescribing, and autonomous client communication in the first release.
- Begin with export/copy workflow while validating demand, then integrate with the dominant local PIMS after securing a design partner.
- Make evidence review, source traceability, uncertain-value confirmation, patient identity, and correction speed first-class product features.
- Build a consented, representative veterinary evaluation set before claiming accuracy.
- Use 3–5 pilot clinics as design partners and measure note completion time, clinically significant error rate, correction burden, and weekly retention.

### Recommended entry wedge

A defensible initial proposition would be: **EU-first veterinary documentation for one underserved local language or specialty, with explicit dictation or controlled ambient capture, strong clinical review, and integration with the dominant regional PIMS.**

A broad English-language “AI veterinary scribe” is not a strong entry wedge because every reviewed direct competitor already offers structured note generation and several have free/low-cost tiers, mature templates, team access, or wider assistants.

### Go/no-go evidence before implementation expands

- At least 10 target veterinarians confirm the same urgent workflow problem and current workaround.
- At least 3 clinics agree to a time-bounded pilot and provide representative, lawfully collected test material.
- A veterinary reviewer defines clinically significant error categories and release thresholds.
- Local counsel confirms the intended-purpose boundary, recording workflow, data-processing structure, and EU AI/privacy obligations.
- The dominant target PIMS has a viable insertion or API path.
- A prototype demonstrates a meaningful advantage over at least three competitors on the same tasks.
- Unit economics work after transcription, generation, storage, support, onboarding, and integration costs.

## EU regulatory references for market entry

- [European Commission: AI Act overview](https://digital-strategy.ec.europa.eu/en/policies/regulatory-framework-ai)
- [European Commission: EU data-protection framework](https://commission.europa.eu/law/law-topic/data-protection/data-protection-eu_en)

These sources provide regulatory orientation, not a legal determination for DocSay. Classification and obligations depend on the final intended purpose, data flow, market, and product behavior.

## Initial market observations

- Ambient exam capture and structured SOAP-note generation are baseline capabilities among direct competitors.
- Custom templates and some form of PIMS transfer are common differentiation points.
- Several vendors extend beyond notes into phone summaries, client communications, record summarization, follow-ups, or clinical chat.
- PIMS integration ranges from native/two-way integration to browser widgets, one-click transfer, and copy/paste. “Integrates” is too imprecise for product requirements.
- Human review is normally left to the clinician; VetSkribe also markets an optional human-scribe workflow.
- Pricing models vary by veterinarian, clinic, usage, support level, and annual commitment.
- Vendor websites make strong time-saving, accuracy, security, and adoption claims. These need independent validation before using them as benchmarks.

## Implications for DocSay discovery

- A generic “audio to SOAP note” proposition will be difficult to distinguish.
- The first use case must specify whether it is ambient capture, explicit dictation, or a real-time interactive assistant.
- DocSay should define the exact integration level: copy/paste, browser insertion, file export, API write-back, or native bidirectional synchronization.
- Safety-oriented review, evidence traceability, uncertainty handling, and correction UX may provide more defensible value than broad feature count.
- Regional languages, local compliance, targeted practice type, offline behavior, and transparent model evaluation remain possible areas to investigate.

## Research method and limitations

- Primary sources were official vendor product, feature, pricing, and security pages.
- Public pages were reviewed on the research date above; no account, demo, trial, or hands-on product test was performed.
- No vendor claims were independently verified.
- Some sites are client-rendered or block automated access, so publicly visible detail was incomplete.
- A proper competitive evaluation should next include demos, standardized workflow tests, sample-output scoring by veterinarians, contract review, and reference calls.

## Questions for the next research pass

- Which countries, languages, species, specialties, and practice sizes does each product actually support?
- What exact audio retention, deletion, model-training, and subprocessor terms apply?
- Which PIMS integrations are native, bidirectional, generally available, and supported in the target country?
- Can each system identify multiple animals and speakers reliably?
- How are ambiguous dosages, units, negation, and uncertain transcript segments surfaced?
- What happens under poor connectivity or provider outage?
- What is the measured correction burden using the same veterinary test set?
- Which products expose APIs or enterprise controls?
