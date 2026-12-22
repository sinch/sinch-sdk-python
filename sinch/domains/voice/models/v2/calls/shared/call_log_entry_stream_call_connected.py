from typing import Literal

from pydantic import Field, StrictInt, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.calls.types.call_log_stream_codec import (
    CallLogStreamCodec,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogStreamCallConnectedPayload(BaseModelConfiguration):
    endpoint: StrictStr = Field(
        default=...,
        description="The WebSocket endpoint receiving the audio stream (`stream.endpoint` in the request).",
    )
    version: StrictInt = Field(
        default=...,
        description="The stream protocol version in use (`stream.streamOptions.version` in the request).",
    )
    codec: CallLogStreamCodec = Field(default=...)
    sample_rate: StrictInt = Field(
        default=...,
        alias="sampleRate",
        description="The audio sampling rate of the stream, in Hz (`stream.streamOptions.sampleRate` in the request).",
    )


class CallLogEntryStreamCallConnected(CallLogEntryBase):
    code: Literal["STREAM_CALL_CONNECTED"] = Field(default=...)
    payload: CallLogStreamCallConnectedPayload = Field(default=...)
