from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogVoiceRelayTtsVoiceNotFoundPayload(BaseModelConfiguration):
    endpoint: StrictStr = Field(
        default=...,
        description="The WebSocket endpoint of the application backend (`voiceRelay.endpoint` in the request).",
    )
    tts_voice: StrictStr = Field(
        default=...,
        alias="ttsVoice",
        description="The requested text-to-speech voice name that was not found.",
    )


class CallLogEntryVoiceRelayTtsVoiceNotFound(CallLogEntryBase):
    code: Literal["VOICE_RELAY_TTS_VOICE_NOT_FOUND"] = Field(default=...)
    payload: CallLogVoiceRelayTtsVoiceNotFoundPayload = Field(default=...)
