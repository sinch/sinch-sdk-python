from typing import Literal

from pydantic import Field, StrictInt, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogEventResponseReceivedPayload(BaseModelConfiguration):
    event_name: StrictStr = Field(
        default=...,
        alias="webhookName",
        description="The name of the event that was triggered.",
    )
    body: StrictStr = Field(
        default=..., description="The body of the event response."
    )
    response_time_ms: StrictInt = Field(
        default=...,
        alias="responseTimeMs",
        description="The time taken to receive the response, in milliseconds.",
    )
    response_code: StrictInt = Field(
        default=...,
        alias="responseCode",
        description="The HTTP status code of the response.",
    )


class CallLogEntryEventResponseReceived(CallLogEntryBase):
    code: Literal["WEBHOOK_RESPONSE_RECEIVED"] = Field(default=...)
    payload: CallLogEventResponseReceivedPayload = Field(default=...)
