from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogBatchCalloutSessionInitiatedPayload(BaseModelConfiguration):
    compiled_body: StrictStr = Field(
        default=...,
        alias="compiledBody",
        description="The call payload produced for this session after batch parameters were applied.",
    )


class CallLogEntryBatchCalloutSessionInitiated(CallLogEntryBase):
    code: Literal["BATCH_CALLOUT_SESSION_INITIATED"] = Field(default=...)
    payload: CallLogBatchCalloutSessionInitiatedPayload = Field(default=...)
