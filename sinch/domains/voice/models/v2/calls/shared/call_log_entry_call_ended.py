from typing import Literal

from pydantic import Field

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.calls.types.call_log_call_end_result import (
    CallLogCallEndResult,
)
from sinch.domains.voice.models.v2.types.call_reason import (
    CallReason,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogCallEndedPayload(BaseModelConfiguration):
    result: CallLogCallEndResult = Field(
        default=..., description="How the call terminated."
    )
    reason: CallReason = Field(
        default=..., description="The underlying cause of the outcome."
    )


class CallLogEntryCallEnded(CallLogEntryBase):
    code: Literal["CALL_ENDED"] = Field(default=...)
    payload: CallLogCallEndedPayload = Field(default=...)
