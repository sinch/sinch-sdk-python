from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogDuplicateCallNamePayload(BaseModelConfiguration):
    value: StrictStr = Field(default=..., description="The duplicated name.")


class CallLogEntryDuplicateCallName(CallLogEntryBase):
    code: Literal["DUPLICATE_CALL_NAME"] = Field(default=...)
    payload: CallLogDuplicateCallNamePayload = Field(default=...)
