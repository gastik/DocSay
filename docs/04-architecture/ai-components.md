# Architectural Decision Record: AI Components (Buy vs. Build)

**Date:** 2026-06-22
**Status:** Approved

## Context
DocSay requires Speech-to-Text (STT) and Large Language Model (LLM) capabilities to transcribe clinical audio and structure it into SOAP notes. The core constraint is strict **GDPR compliance and EU data sovereignty**, requiring immediate data deletion post-transcription and 100% processing on EU servers.

## Decision
We will **buy/rent** commercial APIs for both STT and LLM instead of building or self-hosting open-source models for the initial rollout. This decision maximizes speed-to-market while utilizing enterprise-grade compliance tools to satisfy GDPR.

### 1. Large Language Model (LLM) Strategy
*   **Provider:** Microsoft Azure OpenAI (or Google Vertex AI, whichever proves easiest during initial API integration tests).
*   **GDPR Configuration (CRITICAL):**
    *   **Deployment Region:** Must be explicitly deployed in an EU region (e.g., EU DataZone or `europe-west`).
    *   **Zero Retention:** We will apply for **Modified Abuse Monitoring** from Microsoft (or configure equivalent Assured Workloads in Google) to completely disable the default 30-day retention of prompts and completions. This is non-negotiable for our "immediate deletion" guarantee.
    *   **No Training:** Both platforms contractually guarantee that enterprise API data is not used to train foundation models.

### 2. Speech-to-Text (STT) Strategy
*   **Provider:** Managed EU-centric commercial APIs (e.g., Gladia or AssemblyAI EU).
*   **GDPR Configuration (CRITICAL):**
    *   **Endpoint Location:** API requests must explicitly target the provider's EU endpoints.
    *   **Zero Retention Mode:** The API request must include the necessary flags (e.g., `zero_retention: true`) to ensure the audio is purged from the provider's servers immediately after transcription.

## Consequences
*   **Positive:** Faster time-to-market; lower initial infrastructure maintenance burden; leverages billions of dollars of R&D from top AI labs.
*   **Negative:** Vendor lock-in risk; ongoing API costs per minute/token; reliance on third-party uptime.
*   **Mitigation:** We will build adapter interfaces around the STT and LLM clients in the Python backend. This allows us to swap providers (or eventually self-host Whisper) if pricing or compliance terms change.
