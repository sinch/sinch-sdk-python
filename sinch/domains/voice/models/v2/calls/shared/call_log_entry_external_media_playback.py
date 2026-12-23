from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogExternalMediaPlaybackPayload(BaseModelConfiguration):
    message_name: StrictStr = Field(
        default=...,
        alias="messageName",
        description="The name identifying the message within the call (`messageName` in the SVAML).",
    )
    url: StrictStr = Field(
        default=..., description="The location of the media file."
    )


class CallLogEntryExternalMediaPlayback(CallLogEntryBase):
    code: Literal["EXTERNAL_MEDIA_PLAYBACK"] = Field(default=...)
    payload: CallLogExternalMediaPlaybackPayload = Field(default=...)
