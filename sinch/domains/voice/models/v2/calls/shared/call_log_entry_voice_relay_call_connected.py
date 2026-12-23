from typing import Literal

from pydantic import Field, StrictBool, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogVoiceRelayCallConnectedPayload(BaseModelConfiguration):
    endpoint: StrictStr = Field(
        default=...,
        description="The WebSocket endpoint of the application backend (`voiceRelay.endpoint` in the request).",
    )
    tts_voice: StrictStr = Field(
        default=...,
        alias="ttsVoice",
        description="The default text-to-speech voice used on the connection (`voiceRelay.ttsVoice` in the request).",
    )
    stt_language: StrictStr = Field(
        default=...,
        alias="sttLanguage",
        description="The BCP-47 language tag used for speech-to-text transcription (`voiceRelay.sttLanguage` in the request).",
    )
    enable_interruptions: StrictBool = Field(
        default=...,
        alias="enableInterruptions",
        description="Whether text-to-speech playback is interrupted when inbound speech is detected (`voiceRelay.enableInterruptions` in the request).",
    )


class CallLogEntryVoiceRelayCallConnected(CallLogEntryBase):
    code: Literal["VOICE_RELAY_CALL_CONNECTED"] = Field(default=...)
    payload: CallLogVoiceRelayCallConnectedPayload = Field(default=...)
