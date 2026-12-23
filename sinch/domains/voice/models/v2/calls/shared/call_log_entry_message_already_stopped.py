from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogMessageAlreadyStoppedPayload(BaseModelConfiguration):
    message_name: StrictStr = Field(
        default=...,
        alias="messageName",
        description="The name identifying the message within the call (`messageName` in the SVAML).",
    )


class CallLogEntryMessageAlreadyStopped(CallLogEntryBase):
    code: Literal["MESSAGE_ALREADY_STOPPED"] = Field(default=...)
    payload: CallLogMessageAlreadyStoppedPayload = Field(default=...)
