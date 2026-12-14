from typing import Any, Dict, Literal

from pydantic import Field

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)


class CallLogEntryCallAnswered(CallLogEntryBase):
    code: Literal["CALL_ANSWERED"] = Field(default=...)
    payload: Dict[str, Any] = Field(default=...)
