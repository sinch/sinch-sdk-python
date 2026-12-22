from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogExternalMediaDownloadedPayload(BaseModelConfiguration):
    message_name: StrictStr = Field(
        default=...,
        alias="messageName",
        description="The name identifying the message within the call (`messageName` in the SVAML).",
    )
    url: StrictStr = Field(
        default=...,
        description="The location the media file was downloaded from.",
    )


class CallLogEntryExternalMediaDownloaded(CallLogEntryBase):
    code: Literal["EXTERNAL_MEDIA_DOWNLOADED"] = Field(default=...)
    payload: CallLogExternalMediaDownloadedPayload = Field(default=...)
