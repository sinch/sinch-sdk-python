from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogDuplicateRecordingNamePayload(BaseModelConfiguration):
    value: StrictStr = Field(default=..., description="The duplicated name.")


class CallLogEntryDuplicateRecordingName(CallLogEntryBase):
    code: Literal["DUPLICATE_RECORDING_NAME"] = Field(default=...)
    payload: CallLogDuplicateRecordingNamePayload = Field(default=...)
