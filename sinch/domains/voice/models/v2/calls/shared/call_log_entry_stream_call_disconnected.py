from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogStreamCallDisconnectedPayload(BaseModelConfiguration):
    endpoint: StrictStr = Field(
        default=...,
        description="The WebSocket endpoint receiving the audio stream (`stream.endpoint` in the request).",
    )


class CallLogEntryStreamCallDisconnected(CallLogEntryBase):
    code: Literal["STREAM_CALL_DISCONNECTED"] = Field(default=...)
    payload: CallLogStreamCallDisconnectedPayload = Field(default=...)
