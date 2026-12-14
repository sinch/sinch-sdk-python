from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogVoiceRelayCallDisconnectedPayload(BaseModelConfiguration):
    endpoint: StrictStr = Field(
        default=...,
        description="The WebSocket endpoint of the application backend (`voiceRelay.endpoint` in the request).",
    )


class CallLogEntryVoiceRelayCallDisconnected(CallLogEntryBase):
    code: Literal["VOICE_RELAY_CALL_DISCONNECTED"] = Field(default=...)
    payload: CallLogVoiceRelayCallDisconnectedPayload = Field(default=...)
