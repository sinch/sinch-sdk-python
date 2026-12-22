from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogStreamCallFailedPayload(BaseModelConfiguration):
    endpoint: StrictStr = Field(
        default=...,
        description="The WebSocket endpoint receiving the audio stream (`stream.endpoint` in the request).",
    )
    message: StrictStr = Field(
        default=..., description="A description of the failure."
    )


class CallLogEntryStreamCallFailed(CallLogEntryBase):
    code: Literal["STREAM_CALL_FAILED"] = Field(default=...)
    payload: CallLogStreamCallFailedPayload = Field(default=...)
