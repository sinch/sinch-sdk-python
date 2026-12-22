from typing import Literal

from pydantic import Field, StrictInt

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogDialingPayload(BaseModelConfiguration):
    dial_timeout_duration_seconds: StrictInt = Field(
        default=...,
        alias="dialTimeoutDurationSeconds",
        description="The maximum time to wait for the call to be answered, in seconds.",
    )
    max_call_duration_seconds: StrictInt = Field(
        default=...,
        alias="maxCallDurationSeconds",
        description="The maximum duration allowed for the call once answered, in seconds.",
    )


class CallLogEntryDialing(CallLogEntryBase):
    code: Literal["DIALING"] = Field(default=...)
    payload: CallLogDialingPayload = Field(default=...)
