# Audio Pipeline

## What belongs here

- Capture, buffering, transport, transcription, synthesis, and playback flow.
- Supported formats, sample rates, channels, and codecs.
- Voice activity detection, speaker separation, noise handling, and interruption behavior.
- Latency budgets and error recovery at every stage.
- Audio storage and deletion rules.

## Example content

| Stage | Example responsibility | Failure behavior to define |
| --- | --- | --- |
| Capture | Request permission and collect supported mono audio | Explain denial and allow device retry. |
| Buffer | Hold short chunks until acknowledged | Bound memory and preserve ordering during brief disconnects. |
| Transport | Send authenticated, sequenced chunks | Retry safely without duplicating audio. |
| Transcription | Return partial and final timestamped segments | Mark low-confidence segments for review. |
| Note generation | Convert finalized segments into a structured draft | Never fill missing facts with plausible content. |
| Playback | Speak short assistant responses when enabled | Permit immediate interruption and muting. |

An eventual latency budget should allocate target time to capture buffering, network transport, transcription, generation, and rendering.

## Questions to answer

- Is the assistant push-to-talk, wake-word, or continuously listening?
- Must it distinguish clinician, client, and other speakers?
- What background noise conditions are expected?
- Is partial live transcription required?
- Can users interrupt synthesized speech?
- What is the maximum acceptable end-to-end latency?
- Is raw audio retained, and if so, why and for how long?
- How is consent state reflected in recording behavior?
