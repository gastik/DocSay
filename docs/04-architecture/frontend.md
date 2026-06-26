# CoffeeScript Frontend Design

## What belongs here

- Target platforms, browser support, CoffeeScript version, and UI framework.
- Application structure, state management, routing, and build tooling.
- Audio capture, playback, permissions, and device handling.
- Accessibility, error handling, telemetry, and test strategy.

## Example content

- Screens: sign-in, encounter selection, recording, transcript and note review, export result, and settings.
- Recording state machine: `idle → requesting_permission → recording → processing → review → approved` with explicit error states.
- UI invariant: the microphone state and selected animal remain visible whenever capture is possible.
- Accessibility: all recording actions work by keyboard, status changes are announced to assistive technology, and state is not indicated by color alone.
- Build output: CoffeeScript compiles to browser-targeted JavaScript with source maps and reproducible production builds.
- Tests: state transitions, permission denial, reconnect, edit and approval flow, and browser-level audio mocks.

## Questions to answer

- Is the frontend a web app, desktop app, mobile app, or embedded client?
- Why is CoffeeScript required, and which maintained toolchain supports it?
- Which JavaScript framework, if any, will CoffeeScript target?
- How are microphone permissions and device selection handled?
- What happens if recording is interrupted or the browser sleeps?
- Which browsers and hardware must be supported?
- How will frontend code be tested and statically checked?
