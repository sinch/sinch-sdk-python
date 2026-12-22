from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogEventRequestSentPayload(BaseModelConfiguration):
    event_name: StrictStr = Field(
        default=...,
        alias="webhookName",
        description="The name of the event that was triggered.",
    )
    url: StrictStr = Field(
        default=...,
        description="The destination the event request was sent to.",
    )
    body: StrictStr = Field(
        default=..., description="The body of the event request."
    )


class CallLogEntryEventRequestSent(CallLogEntryBase):
    code: Literal["WEBHOOK_REQUEST_SENT"] = Field(default=...)
    payload: CallLogEventRequestSentPayload = Field(default=...)
