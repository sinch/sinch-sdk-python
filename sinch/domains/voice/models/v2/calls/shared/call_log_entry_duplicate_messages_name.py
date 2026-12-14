from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogDuplicateMessagesNamePayload(BaseModelConfiguration):
    value: StrictStr = Field(default=..., description="The duplicated name.")


class CallLogEntryDuplicateMessagesName(CallLogEntryBase):
    code: Literal["DUPLICATE_MESSAGES_NAME"] = Field(default=...)
    payload: CallLogDuplicateMessagesNamePayload = Field(default=...)
