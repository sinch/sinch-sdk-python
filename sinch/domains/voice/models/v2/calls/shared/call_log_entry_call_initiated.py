from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.calls.types.call_log_call_type import (
    CallLogCallType,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogCallInitiatedPayload(BaseModelConfiguration):
    call_type: CallLogCallType = Field(
        default=...,
        alias="callType",
        description="The type of endpoint the call leg connects to.",
    )
    from_: StrictStr = Field(
        default=...,
        alias="from",
        description="The origin of the call, as a phone number, SIP URI or identity.",
    )
    to: StrictStr = Field(
        default=...,
        description="The destination of the call, as a phone number, SIP URI or identity.",
    )
    call_name: StrictStr = Field(
        default=...,
        alias="callName",
        description="The name of the call leg (`callName` in the SVAML). When the producing service only knew an internal routing identifier it is resolved from the call's own name at read time, so clients always see the customer-facing name.",
    )


class CallLogEntryCallInitiated(CallLogEntryBase):
    code: Literal["CALL_INITIATED"] = Field(default=...)
    payload: CallLogCallInitiatedPayload = Field(default=...)
