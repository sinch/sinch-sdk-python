from typing import Any, Dict, Literal

from pydantic import Field

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)


class CallLogEntryTranscriptionDelivered(CallLogEntryBase):
    code: Literal["TRANSCRIPTION_DELIVERED"] = Field(default=...)
    payload: Dict[str, Any] = Field(default=...)
