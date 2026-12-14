from typing import Literal

from pydantic import Field, StrictInt, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogBatchCalloutApiRequestPayload(BaseModelConfiguration):
    ttl_seconds: StrictInt = Field(
        default=...,
        alias="ttlSeconds",
        description="The time-to-live requested for the batch, in seconds.",
    )
    requested_cps: StrictInt = Field(
        default=...,
        alias="requestedCps",
        description="The maximum call initiation rate requested for the batch, in calls per second.",
    )
    body: StrictStr = Field(
        default=..., description="The body of the batch callout API request."
    )


class CallLogEntryBatchCalloutApiRequest(CallLogEntryBase):
    code: Literal["BATCH_CALLOUT_API_REQUEST"] = Field(default=...)
    payload: CallLogBatchCalloutApiRequestPayload = Field(default=...)
