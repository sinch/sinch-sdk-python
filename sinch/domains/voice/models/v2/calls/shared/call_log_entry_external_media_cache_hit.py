from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogExternalMediaCacheHitPayload(BaseModelConfiguration):
    message_name: StrictStr = Field(
        default=...,
        alias="messageName",
        description="The name identifying the message within the call (`messageName` in the SVAML).",
    )
    url: StrictStr = Field(
        default=..., description="The location of the cached media file."
    )


class CallLogEntryExternalMediaCacheHit(CallLogEntryBase):
    code: Literal["EXTERNAL_MEDIA_CACHE_HIT"] = Field(default=...)
    payload: CallLogExternalMediaCacheHitPayload = Field(default=...)
