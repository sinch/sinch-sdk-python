from typing import Literal

from pydantic import Field, StrictInt

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogAmdNoBeepPayload(BaseModelConfiguration):
    duration_ms: StrictInt = Field(
        default=...,
        alias="durationMs",
        description="The time spent listening for a beep, in milliseconds.",
    )


class CallLogEntryAmdNoBeep(CallLogEntryBase):
    code: Literal["AMD_NO_BEEP"] = Field(default=...)
    payload: CallLogAmdNoBeepPayload = Field(default=...)
