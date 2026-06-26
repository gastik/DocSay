# External Integrations

## What belongs here

- Practice management systems, record systems, identity providers, AI vendors, and communication services.
- Data exchanged, protocol, ownership, credentials, limits, and failure behavior for each integration.
- Import, export, synchronization, and conflict-resolution rules.
- Vendor evaluation and exit plans.

## Example content

| Integration | Data exchanged | Direction | Failure fallback |
| --- | --- | --- | --- |
| PIMS | animal context and approved note | Read/write | Copy or download approved text for manual entry. |
| Speech-to-text provider | audio chunks and vocabulary hints | Outbound/results inbound | Preserve audio only if permitted; allow retry or alternate provider. |
| Language-model provider | bounded transcript and note schema | Outbound/draft inbound | Keep transcript available and report generation failure. |
| Identity provider | user identity and group claims | Bidirectional authentication | Defined emergency access or support procedure. |

For each vendor, record contract terms, region, retention, training policy, API limits, authentication, monitoring, and replacement cost.

## Questions to answer

- Which practice management systems must be supported first?
- Do they provide usable and licensed APIs?
- Is integration read-only, write-only, or bidirectional?
- Which speech, language-model, and text-to-speech providers are candidates?
- May providers retain or train on submitted data?
- How are rate limits, outages, and schema changes handled?
- What manual fallback exists without an integration?
