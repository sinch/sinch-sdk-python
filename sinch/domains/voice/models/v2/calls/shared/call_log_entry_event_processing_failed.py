from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogEventProcessingFailedPayload(BaseModelConfiguration):
    event_name: StrictStr = Field(
        default=...,
        alias="webhookName",
        description="The name of the event that was triggered.",
    )
    message: StrictStr = Field(
        default=..., description="A description of the processing failure."
    )


class CallLogEntryEventProcessingFailed(CallLogEntryBase):
    code: Literal["WEBHOOK_PROCESSING_FAILED"] = Field(default=...)
    payload: CallLogEventProcessingFailedPayload = Field(default=...)
