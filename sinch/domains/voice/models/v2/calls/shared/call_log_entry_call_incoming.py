from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.calls.types.call_log_incoming_call_type import (
    CallLogIncomingCallType,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogCallIncomingPayload(BaseModelConfiguration):
    call_type: CallLogIncomingCallType = Field(
        default=...,
        alias="callType",
        description="The type of endpoint the call originates from.",
    )
    from_: StrictStr = Field(
        default=...,
        alias="from",
        description="The origin of the call, as a phone number, SIP URI or in-app identity.",
    )
    to: StrictStr = Field(
        default=...,
        description="The destination of the call, as a phone number, SIP URI or in-app identity.",
    )


class CallLogEntryCallIncoming(CallLogEntryBase):
    code: Literal["CALL_INCOMING"] = Field(default=...)
    payload: CallLogCallIncomingPayload = Field(default=...)
