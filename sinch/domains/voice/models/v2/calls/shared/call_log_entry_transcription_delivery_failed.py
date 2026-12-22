from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogTranscriptionDeliveryFailedPayload(BaseModelConfiguration):
    message: StrictStr = Field(
        default=..., description="A description of the delivery failure."
    )


class CallLogEntryTranscriptionDeliveryFailed(CallLogEntryBase):
    code: Literal["TRANSCRIPTION_DELIVERY_FAILED"] = Field(default=...)
    payload: CallLogTranscriptionDeliveryFailedPayload = Field(default=...)
