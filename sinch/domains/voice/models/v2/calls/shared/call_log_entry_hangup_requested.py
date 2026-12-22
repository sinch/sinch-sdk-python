from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogHangupRequestedPayload(BaseModelConfiguration):
    call_name: StrictStr = Field(
        default=...,
        alias="callName",
        description="The name of the call leg (`callName` in the SVAML). When the producing service only knew an internal routing identifier it is resolved from the call's own name at read time, so clients always see the customer-facing name.",
    )


class CallLogEntryHangupRequested(CallLogEntryBase):
    code: Literal["HANGUP_REQUESTED"] = Field(default=...)
    payload: CallLogHangupRequestedPayload = Field(default=...)
