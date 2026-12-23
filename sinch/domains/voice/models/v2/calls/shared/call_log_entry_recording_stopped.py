from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogRecordingStoppedPayload(BaseModelConfiguration):
    recording_name: StrictStr = Field(
        default=...,
        alias="recordingName",
        description="The name identifying the recording within the call (`recordingName` in the SVAML).",
    )


class CallLogEntryRecordingStopped(CallLogEntryBase):
    code: Literal["RECORDING_STOPPED"] = Field(default=...)
    payload: CallLogRecordingStoppedPayload = Field(default=...)
