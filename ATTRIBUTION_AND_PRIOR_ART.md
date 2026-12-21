# Attribution and Prior Art

## Clean-Room Implementation Statement

`ai-voice-agents-directory` is an original, clean-room Python standard-library catalog (`data.py`), CLI (`main.py`), and deterministic Markdown report generator (`report.py`) released under the [MIT License](LICENSE). No audio codecs, model weights, telephony SDKs, or proprietary source files are vendored in this repository.

## Foundational Realtime Media & Speech Standards

This directory indexes open-source frameworks and hosted services built upon public real-time communication and speech technologies:

- **Realtime Transport & Telephony Standards**: IETF/W3C WebRTC, RTP/SRTP, SIP, and PSTN programmable voice gateways.
- **Open Speech & Pipeline Ecosystems**: OpenAI Whisper (MIT), LiveKit Agents (Apache-2.0), Pipecat (BSD-2-Clause), and commercial voice-agent, STT/TTS, and telephony providers listed in [`data.py`](data.py), each governed by its own upstream license and terms of service.
