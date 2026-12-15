import pytest

from sinch.domains.voice.models.v2.svaml.shared.recording_destination import (
    RecordingDestinationAws,
)
from sinch.domains.voice.models.v2.svaml.shared.recording_options import (
    RecordingOptions,
)

AWS_DESTINATION = {
    "aws": {
        "url": "s3://voice-recordings-prod/calls",
        "credentials": {
            "type": "ACCESS_KEY_PAIR",
            "accessKeyPair": {"accessKey": "key", "secretKey": "secret"},
        },
        "region": "eu-central-1",
    }
}


def test_recording_options_expects_parsed_destination_object():
    """Test that the model parses a destination object and dumps by alias."""
    model = RecordingOptions(
        format="MP3",
        recording_type="COMBINED",
        destination=AWS_DESTINATION,
        transcription_options={
            "is_enabled": True,
            "locale": "en-US",
            "destination": {"https": {"url": "https://example.com/t.json"}},
        },
    )

    assert model.format == "MP3"
    assert model.recording_type == "COMBINED"
    assert isinstance(model.destination, RecordingDestinationAws)
    assert model.destination.aws.region == "eu-central-1"
    assert model.destination_url is None
    assert model.credentials is None

    alias_dump = model.model_dump(by_alias=True, exclude_none=True)
    assert alias_dump["recordingType"] == "COMBINED"
    assert alias_dump["destination"] == AWS_DESTINATION
    assert alias_dump["transcriptionOptions"]["destination"] == {
        "https": {"url": "https://example.com/t.json"}
    }


@pytest.mark.parametrize(
    "destination", ["AWS", "GCP", "AZURE", "UNEXPECTED_VALUE"]
)
def test_recording_options_expects_deprecated_string_destination_accepted(
    destination,
):
    """Test that the deprecated string destination is still accepted."""
    model = RecordingOptions(
        destination=destination,
        destination_url="s3://voice-recordings-prod/calls",
        credentials="accessKeyId:secretAccessKey:eu-central-1",
    )

    assert model.destination == destination
    assert model.destination_url == "s3://voice-recordings-prod/calls"
    assert model.credentials == "accessKeyId:secretAccessKey:eu-central-1"

    alias_dump = model.model_dump(by_alias=True, exclude_none=True)
    assert alias_dump == {
        "destination": destination,
        "destinationUrl": "s3://voice-recordings-prod/calls",
        "credentials": "accessKeyId:secretAccessKey:eu-central-1",
    }


def test_recording_options_expects_deprecated_destination_url_without_destination():
    """Test that destination_url and credentials work without destination."""
    model = RecordingOptions(
        destination_url="s3://bucket/calls", credentials="key:secret:region"
    )

    assert model.destination is None
    assert model.model_dump(by_alias=True, exclude_none=True) == {
        "destinationUrl": "s3://bucket/calls",
        "credentials": "key:secret:region",
    }


def test_recording_options_expects_all_optionals_default_to_none():
    """Test that all fields default to None."""
    model = RecordingOptions()

    assert model.format is None
    assert model.recording_type is None
    assert model.destination is None
    assert model.destination_url is None
    assert model.credentials is None
    assert model.transcription_options is None
