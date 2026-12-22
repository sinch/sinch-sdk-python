from typing import Optional

from pydantic import Field, StrictBool, StrictStr

from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)
from sinch.domains.voice.models.v2.svaml.shared.recording_destination import (
    RecordingDestination,
)


class TranscriptionOptions(BaseModelConfiguration):
    is_enabled: StrictBool = Field(
        default=...,
        alias="isEnabled",
        description="If true, the recording will be transcribed to text.",
    )
    locale: Optional[StrictStr] = Field(
        default=None, description="Language code in BCP-47 format."
    )
    destination: Optional[RecordingDestination] = Field(
        default=None,
        description="The storage the transcript is delivered to. When omitted, the transcript is stored next to the recording, unless the recording uses an `https` destination. A pre-signed URL points to a single file, so the transcript has no location to be stored in; set this destination to receive the transcript in that case.",
    )
