from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogRecordingDeliveredPayload(BaseModelConfiguration):
    recording_name: StrictStr = Field(
        default=...,
        alias="recordingName",
        description="The name identifying the recording within the call (`recordingName` in the SVAML).",
    )
    destination_url: StrictStr = Field(
        default=...,
        alias="destinationUrl",
        description="The destination the recording is delivered to.",
    )


class CallLogEntryRecordingDelivered(CallLogEntryBase):
    code: Literal["RECORDING_DELIVERED"] = Field(default=...)
    payload: CallLogRecordingDeliveredPayload = Field(default=...)
