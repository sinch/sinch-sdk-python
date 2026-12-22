from typing import Literal

from pydantic import Field, StrictInt, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogCalloutApiResponsePayload(BaseModelConfiguration):
    body: StrictStr = Field(
        default=...,
        description="The body of the callout API response. Values of `credentials` properties are masked (`***`).",
    )
    response_code: StrictInt = Field(
        default=...,
        alias="responseCode",
        description="The HTTP status code of the response.",
    )
    response_time_ms: StrictInt = Field(
        default=...,
        alias="responseTimeMs",
        description="The time taken to produce the response, in milliseconds.",
    )


class CallLogEntryCalloutApiResponse(CallLogEntryBase):
    code: Literal["CALLOUT_API_RESPONSE"] = Field(default=...)
    payload: CallLogCalloutApiResponsePayload = Field(default=...)
