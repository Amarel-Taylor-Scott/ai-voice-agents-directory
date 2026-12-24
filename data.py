"""AI Voice Agents Directory - curated registry.

A catalog of tools for building real-time, conversational **voice AI agents**:
end-to-end voice-agent platforms, realtime media/orchestration infrastructure,
a few core speech (STT/TTS) building blocks, and the telephony APIs that connect
agents to phone calls.

This is the *voice-agent* catalog (orchestration, turn-taking, realtime,
telephony), distinct from a raw TTS/STT API list; only a handful of core
speech blocks are included for context. Each entry records: name, org, category,
whether it is open source, its license (or "Proprietary"), a short note, and a
canonical link (GitHub repo for OSS, homepage for hosted services). Uncertain
licenses/entries are omitted rather than guessed.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    voice_agent_platform = "voice_agent_platform"
    realtime_infra = "realtime_infra"
    speech_block = "speech_block"
    telephony = "telephony"

    @property
    def label(self) -> str:
        return {
            "voice_agent_platform": "Voice Agent Platforms",
            "realtime_infra": "Realtime Voice Infrastructure",
            "speech_block": "Speech Building Blocks (STT / TTS)",
            "telephony": "Telephony & Comms APIs",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo for OSS, homepage for hosted services
    open_source: bool
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry - curated, public voice-AI agent tools (links only).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Voice agent platforms ---
    Tool("Vapi", "Vapi", Category.voice_agent_platform, "https://vapi.ai", False, "Proprietary",
         note="Developer platform to build, test and deploy voice agents.",
         tags=("platform", "developer", "popular")),
    Tool("Retell AI", "Retell AI", Category.voice_agent_platform, "https://www.retellai.com", False, "Proprietary",
         note="Build and run production voice agents for calls.",
         tags=("platform", "calls")),
    Tool("Bland AI", "Bland AI", Category.voice_agent_platform, "https://www.bland.ai", False, "Proprietary",
         note="Phone-calling AI agents at scale (self-hosted infra).",
         tags=("phone", "scale")),
    Tool("Synthflow", "Synthflow", Category.voice_agent_platform, "https://synthflow.ai", False, "Proprietary",
         note="No-code builder for AI phone-call agents.",
         tags=("no-code", "phone")),
    Tool("Hermes", "Hermes", Category.voice_agent_platform, "https://buildwithhermes.com", False, "Proprietary",
         note="White-label voice agent platform for agencies, with built-in CRM, campaigns and per-client usage billing.",
         tags=("platform", "white-label", "agency")),
    Tool("Voiceflow", "Voiceflow", Category.voice_agent_platform, "https://www.voiceflow.com", False, "Proprietary",
         note="Design and build conversational/voice agents collaboratively.",
         tags=("design", "low-code")),
    Tool("ElevenLabs", "ElevenLabs", Category.voice_agent_platform, "https://elevenlabs.io", False, "Proprietary",
         note="Conversational AI agents on top of high-quality TTS.",
         tags=("tts", "conversational")),
    Tool("Hume AI", "Hume AI", Category.voice_agent_platform, "https://www.hume.ai", False, "Proprietary",
         note="Empathic Voice Interface (EVI): emotionally aware voice agents.",
         tags=("empathic", "evi")),
    Tool("PolyAI", "PolyAI", Category.voice_agent_platform, "https://poly.ai", False, "Proprietary",
         note="Enterprise voice assistants for customer service.",
         tags=("enterprise", "cx")),
    Tool("Workforce Wave", "Workforce Wave", Category.voice_agent_platform, "https://www.workforcewave.com", False, "Proprietary",
         note="AI voice receptionist for inbound calls, appointment booking, and lead capture.",
         tags=("receptionist", "phone", "smb")),
    Tool("PTALK", "PTALK", Category.voice_agent_platform, "https://en.ptalkai.com", False, "Proprietary",
         note="Custom voice-AI agent hardware OEM/ODM platform and multilingual smart voice devices.",
         tags=("hardware", "oem", "multilingual")),

    # --- Realtime voice infrastructure ---
    Tool("LiveKit Agents", "LiveKit", Category.realtime_infra,
         "https://github.com/livekit/agents", True, "Apache-2.0",
         note="Open-source framework for realtime voice/video AI agents over WebRTC.",
         tags=("webrtc", "framework", "popular")),
    Tool("Pipecat", "Pipecat (Daily)", Category.realtime_infra,
         "https://github.com/pipecat-ai/pipecat", True, "BSD-2-Clause",
         note="Open-source framework for realtime voice & multimodal agents.",
         tags=("framework", "pipeline")),
    Tool("Daily", "Daily", Category.realtime_infra, "https://www.daily.co", False, "Proprietary",
         note="WebRTC transport/infra for realtime audio-video AI (makers of Pipecat).",
         tags=("webrtc", "transport")),
    Tool("Agora", "Agora", Category.realtime_infra, "https://www.agora.io", False, "Proprietary",
         note="Realtime voice/video SDKs with conversational-AI tooling.",
         tags=("sdk", "rtc")),

    # --- Speech building blocks (STT / TTS) ---
    Tool("Deepgram", "Deepgram", Category.speech_block, "https://deepgram.com", False, "Proprietary",
         note="Low-latency speech-to-text (and a voice-agent API).",
         tags=("stt", "low-latency")),
    Tool("AssemblyAI", "AssemblyAI", Category.speech_block, "https://www.assemblyai.com", False, "Proprietary",
         note="Speech-to-text and audio intelligence APIs.",
         tags=("stt", "audio-intelligence")),
    Tool("Cartesia", "Cartesia", Category.speech_block, "https://cartesia.ai", False, "Proprietary",
         note="Ultra-low-latency text-to-speech (Sonic) for realtime agents.",
         tags=("tts", "low-latency")),
    Tool("Whisper", "OpenAI", Category.speech_block,
         "https://github.com/openai/whisper", True, "MIT",
         note="Open-source automatic speech recognition model.",
         tags=("stt", "open-weights")),
    Tool("Speechmatics", "Speechmatics", Category.speech_block, "https://www.speechmatics.com", False, "Proprietary",
         note="Accurate, multilingual speech-to-text.",
         tags=("stt", "multilingual")),

    # --- Telephony & comms APIs ---
    Tool("Twilio", "Twilio", Category.telephony, "https://www.twilio.com", False, "Proprietary",
         note="Programmable voice/SMS; common PSTN layer for phone agents.",
         tags=("pstn", "voice", "popular")),
    Tool("Telnyx", "Telnyx", Category.telephony, "https://telnyx.com", False, "Proprietary",
         note="Voice/messaging APIs and private network for telephony.",
         tags=("pstn", "voice")),
    Tool("Vonage", "Vonage", Category.telephony, "https://www.vonage.com", False, "Proprietary",
         note="Communications APIs (voice/SMS) for connecting agents to calls.",
         tags=("voice", "sms")),
]
