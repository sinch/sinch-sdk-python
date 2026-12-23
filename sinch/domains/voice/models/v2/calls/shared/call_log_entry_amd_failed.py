from typing import Literal

from pydantic import Field, StrictInt

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogAmdFailedPayload(BaseModelConfiguration):
    duration_ms: StrictInt = Field(
        default=...,
        alias="durationMs",
        description="The time answering machine detection ran before it failed, in milliseconds. `0` when it could not be started.",
    )


class CallLogEntryAmdFailed(CallLogEntryBase):
    code: Literal["AMD_FAILED"] = Field(default=...)
    payload: CallLogAmdFailedPayload = Field(default=...)
