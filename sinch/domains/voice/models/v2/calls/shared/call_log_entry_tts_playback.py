from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogTtsPlaybackPayload(BaseModelConfiguration):
    message_name: StrictStr = Field(
        default=...,
        alias="messageName",
        description="The name identifying the message within the call (`messageName` in the SVAML).",
    )
    text: StrictStr = Field(
        default=..., description="The text synthesized into speech."
    )
    voice_name: StrictStr = Field(
        default=...,
        alias="voiceName",
        description="The name of the voice used for synthesis.",
    )


class CallLogEntryTtsPlayback(CallLogEntryBase):
    code: Literal["TTS_PLAYBACK"] = Field(default=...)
    payload: CallLogTtsPlaybackPayload = Field(default=...)
