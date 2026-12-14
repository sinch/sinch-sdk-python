from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogRecordingDeliveryFailedPayload(BaseModelConfiguration):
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
    message: StrictStr = Field(
        default=..., description="A description of the delivery failure."
    )


class CallLogEntryRecordingDeliveryFailed(CallLogEntryBase):
    code: Literal["RECORDING_DELIVERY_FAILED"] = Field(default=...)
    payload: CallLogRecordingDeliveryFailedPayload = Field(default=...)
