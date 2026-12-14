from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogCalloutApiRequestPayload(BaseModelConfiguration):
    body: StrictStr = Field(
        default=...,
        description="The body of the callout API request, as received. Values of `credentials` properties are masked (`***`).",
    )


class CallLogEntryCalloutApiRequest(CallLogEntryBase):
    code: Literal["CALLOUT_API_REQUEST"] = Field(default=...)
    payload: CallLogCalloutApiRequestPayload = Field(default=...)
