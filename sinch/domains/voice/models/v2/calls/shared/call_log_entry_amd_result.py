from typing import Literal

from pydantic import Field, StrictInt

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.calls.types.call_log_amd_result_type import (
    CallLogAmdResultType,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogAmdResultPayload(BaseModelConfiguration):
    result: CallLogAmdResultType = Field(
        default=..., description="The detection outcome."
    )
    duration_ms: StrictInt = Field(
        default=...,
        alias="durationMs",
        description="The time taken to reach the detection outcome, in milliseconds.",
    )


class CallLogEntryAmdResult(CallLogEntryBase):
    code: Literal["AMD_RESULT"] = Field(default=...)
    payload: CallLogAmdResultPayload = Field(default=...)
