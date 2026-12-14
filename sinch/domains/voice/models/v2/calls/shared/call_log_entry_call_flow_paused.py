from typing import Literal

from pydantic import Field, StrictInt

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogCallFlowPausedPayload(BaseModelConfiguration):
    duration_ms: StrictInt = Field(
        default=...,
        alias="durationMs",
        description="The duration of the pause, in milliseconds.",
    )


class CallLogEntryCallFlowPaused(CallLogEntryBase):
    code: Literal["CALL_FLOW_PAUSED"] = Field(default=...)
    payload: CallLogCallFlowPausedPayload = Field(default=...)
