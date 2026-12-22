from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogPlaybackStoppedPayload(BaseModelConfiguration):
    message_names: StrictStr = Field(
        default=...,
        alias="messageNames",
        description="The names of the messages whose playback was stopped, comma-separated.",
    )
    flags: StrictStr = Field(
        default=...,
        description="The options applied when stopping playback. Empty when no options were applied.",
    )


class CallLogEntryPlaybackStopped(CallLogEntryBase):
    code: Literal["PLAYBACK_STOPPED"] = Field(default=...)
    payload: CallLogPlaybackStoppedPayload = Field(default=...)
