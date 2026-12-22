from typing import Literal

from pydantic import Field, StrictInt, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogMenuStartedPayload(BaseModelConfiguration):
    minimum_input_length: StrictInt = Field(
        default=...,
        alias="minimumInputLength",
        description="The minimum number of input characters accepted.",
    )
    maximum_input_length: StrictInt = Field(
        default=...,
        alias="maximumInputLength",
        description="The maximum number of input characters accepted.",
    )
    terminating_sequence: StrictStr = Field(
        default=...,
        alias="terminatingSequence",
        description="The sequence that ends input collection. Empty when none is configured.",
    )
    input_timeout_duration_seconds: StrictInt = Field(
        default=...,
        alias="inputTimeoutDurationSeconds",
        description="The maximum time allowed to collect input, in seconds.",
    )
    repeat_count: StrictInt = Field(
        default=...,
        alias="repeatCount",
        description="The number of times the prompt is repeated when input is not matched.",
    )


class CallLogEntryMenuStarted(CallLogEntryBase):
    code: Literal["MENU_STARTED"] = Field(default=...)
    payload: CallLogMenuStartedPayload = Field(default=...)
