from typing import Literal

from pydantic import Field, StrictInt

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogAmdBeepPayload(BaseModelConfiguration):
    duration_ms: StrictInt = Field(
        default=...,
        alias="durationMs",
        description="The time from the start of detection until the beep was detected, in milliseconds.",
    )


class CallLogEntryAmdBeep(CallLogEntryBase):
    code: Literal["AMD_BEEP"] = Field(default=...)
    payload: CallLogAmdBeepPayload = Field(default=...)
