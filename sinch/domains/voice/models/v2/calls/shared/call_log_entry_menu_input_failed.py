from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogMenuInputFailedPayload(BaseModelConfiguration):
    input_sequence: StrictStr = Field(
        default=...,
        alias="inputSequence",
        description="The sequence of DTMF characters received.",
    )


class CallLogEntryMenuInputFailed(CallLogEntryBase):
    code: Literal["MENU_INPUT_FAILED"] = Field(default=...)
    payload: CallLogMenuInputFailedPayload = Field(default=...)
