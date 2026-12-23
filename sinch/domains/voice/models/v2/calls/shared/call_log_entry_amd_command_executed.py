from typing import Any, Dict, Literal

from pydantic import Field

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)


class CallLogEntryAmdCommandExecuted(CallLogEntryBase):
    code: Literal["AMD_COMMAND_EXECUTED"] = Field(default=...)
    payload: Dict[str, Any] = Field(default=...)
