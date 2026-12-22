from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.types.call_reason import (
    CallReason,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogCallFailedPayload(BaseModelConfiguration):
    reason: CallReason = Field(
        default=..., description="The underlying cause of the failure."
    )
    message: StrictStr = Field(
        default=..., description="A description of the failure."
    )


class CallLogEntryCallFailed(CallLogEntryBase):
    code: Literal["CALL_FAILED"] = Field(default=...)
    payload: CallLogCallFailedPayload = Field(default=...)
