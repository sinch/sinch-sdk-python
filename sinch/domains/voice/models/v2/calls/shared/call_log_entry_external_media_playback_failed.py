from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogExternalMediaPlaybackFailedPayload(BaseModelConfiguration):
    message_name: StrictStr = Field(
        default=...,
        alias="messageName",
        description="The name identifying the message within the call (`messageName` in the SVAML).",
    )
    message: StrictStr = Field(
        default=..., description="A description of the playback failure."
    )


class CallLogEntryExternalMediaPlaybackFailed(CallLogEntryBase):
    code: Literal["EXTERNAL_MEDIA_PLAYBACK_FAILED"] = Field(default=...)
    payload: CallLogExternalMediaPlaybackFailedPayload = Field(default=...)
