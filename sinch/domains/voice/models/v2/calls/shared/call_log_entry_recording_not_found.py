from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogRecordingNotFoundPayload(BaseModelConfiguration):
    recording_name: StrictStr = Field(
        default=...,
        alias="recordingName",
        description="The `recordingName` the stop request referred to.",
    )


class CallLogEntryRecordingNotFound(CallLogEntryBase):
    code: Literal["RECORDING_NOT_FOUND"] = Field(default=...)
    payload: CallLogRecordingNotFoundPayload = Field(default=...)
