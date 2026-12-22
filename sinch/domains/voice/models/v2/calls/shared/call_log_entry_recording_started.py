from typing import Literal

from pydantic import Field, StrictBool, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.svaml.types.recording_format_type import (
    RecordingFormatType,
)
from sinch.domains.voice.models.v2.svaml.types.recording_type import (
    RecordingType,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogRecordingStartedPayload(BaseModelConfiguration):
    recording_name: StrictStr = Field(
        default=...,
        alias="recordingName",
        description="The name identifying the recording within the call (`recordingName` in the SVAML).",
    )
    format: RecordingFormatType = Field(
        default=..., description="The audio format of the recording."
    )
    recording_type: RecordingType = Field(
        default=...,
        alias="recordingType",
        description="The voice streams included in the recording.",
    )
    destination_url: StrictStr = Field(
        default=...,
        alias="destinationUrl",
        description="The destination the recording is delivered to.",
    )
    transcription_enabled: StrictBool = Field(
        default=...,
        alias="transcriptionEnabled",
        description="Indicates whether transcription was requested for the recording.",
    )
    transcription_locale: StrictStr = Field(
        default=...,
        alias="transcriptionLocale",
        description="The BCP-47 language code used for transcription. Empty when transcription is not enabled.",
    )


class CallLogEntryRecordingStarted(CallLogEntryBase):
    code: Literal["RECORDING_STARTED"] = Field(default=...)
    payload: CallLogRecordingStartedPayload = Field(default=...)
