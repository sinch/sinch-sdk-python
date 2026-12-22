from typing import TypedDict

from typing_extensions import NotRequired

from sinch.domains.voice.models.v2.svaml.types.recording_destination_dict import (
    RecordingDestinationDict,
)


class TranscriptionOptionsDict(TypedDict):
    is_enabled: bool
    locale: NotRequired[str]
    destination: NotRequired[RecordingDestinationDict]
