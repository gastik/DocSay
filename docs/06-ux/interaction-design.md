# Interaction Design

## What belongs here

- End-to-end interaction flows for voice and screen.
- States for idle, listening, thinking, speaking, confirming, paused, failed, and offline behavior.
- User control, feedback, discoverability, accessibility, and recovery patterns.
- Wireframes and prototypes when available.

## Example content

### Recording screen

- Header: animal name, species, owner identifier, encounter time.
- Primary control: large Start/Stop recording button with text, icon, and status.
- Live region: partial transcript clearly distinguished from finalized text.
- Secondary controls: pause, mute assistant, change microphone, discard with confirmation.
- Persistent notice: whether audio is currently captured and how consent was recorded.

### Recovery example

If connectivity drops, show “Connection lost—recording paused,” preserve only the locally permitted buffer, and require an explicit resume action after reconnection. Never imply that audio was captured when delivery is uncertain.

## Questions to answer

- How does a user start and end an interaction?
- How does the interface show whether audio is being captured?
- What information must remain visible while hands-free?
- Which tasks are better handled by screen than voice?
- How are long outputs summarized for speech?
- How does a user inspect and correct a transcript or note?
- How are errors communicated in a busy clinical setting?
