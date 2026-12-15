import pytest

from sinch.domains.voice.helpers.v2.svaml import Calls, Recording

AWS_DESTINATION = {
    "aws": {
        "url": "s3://bucket/calls",
        "credentials": {
            "type": "ACCESS_KEY_PAIR",
            "access_key_pair": {"access_key": "key", "secret_key": "secret"},
        },
        "region": "eu-central-1",
    }
}
HTTPS_DESTINATION = {"https": {"url": "https://example.com/rec.mp3?sig=abc"}}


def test_options_expects_required_fields_only():
    """Test that omitted optionals are not included."""
    assert Recording.options(HTTPS_DESTINATION) == {
        "destination": HTTPS_DESTINATION
    }


def test_options_expects_all_fields():
    """Test that the options include all the optional fields."""
    assert Recording.options(
        AWS_DESTINATION,
        format="WAV",
        recording_type="INBOUND",
        transcription_options={"is_enabled": True, "locale": "es-ES"},
    ) == {
        "destination": AWS_DESTINATION,
        "format": "WAV",
        "recording_type": "INBOUND",
        "transcription_options": {"is_enabled": True, "locale": "es-ES"},
    }


def test_options_expects_legacy_arguments_sent_as_is():
    """Test that the deprecated string form is not converted."""
    with pytest.warns(DeprecationWarning):
        options = Recording.options(
            "AWS", "s3://bucket/calls", "key:secret:eu-central-1", format="WAV"
        )
    assert options == {
        "destination": "AWS",
        "destination_url": "s3://bucket/calls",
        "credentials": "key:secret:eu-central-1",
        "format": "WAV",
    }


def test_options_expects_deprecation_warning_when_legacy_arguments():
    """Test that the deprecated string form warns and names the replacement."""
    with pytest.warns(DeprecationWarning, match="destination object"):
        Recording.options("GCP", "gs://bucket/calls", "key:secret")


def test_options_expects_no_warning_when_destination_object(recwarn):
    """Test that the destination object form does not warn."""
    Recording.options(AWS_DESTINATION)
    assert not [w for w in recwarn if w.category is DeprecationWarning]


def test_options_expects_type_error_when_legacy_arguments_missing():
    """Test that the string form needs both url and credentials."""
    with pytest.raises(TypeError, match="required"):
        Recording.options("AWS")


def test_options_expects_type_error_when_legacy_arguments_mixed_with_object():
    """Test that url and credentials cannot be combined with an object."""
    with pytest.raises(TypeError, match="only be used"):
        Recording.options(AWS_DESTINATION, "s3://bucket/calls", "a:b:c")


def test_start_expects_all_fields():
    """Test that start builds the command with all its fields."""
    options = Recording.options(AWS_DESTINATION)
    command = Recording.start(
        options,
        name="rec",
        on_finish=[Calls.hangup()],
        on_failure=[Calls.hangup()],
    )

    assert command == {
        "command": "startRecording",
        "recording_name": "rec",
        "recording_options": options,
        "events": {
            "on_finish": [{"command": "hangup"}],
            "on_failure": [{"command": "hangup"}],
        },
    }


def test_start_expects_optionals_omitted_when_not_provided():
    """Test that omitted optionals, including events, are not included."""
    options = Recording.options(HTTPS_DESTINATION)
    assert Recording.start(options) == {
        "command": "startRecording",
        "recording_options": options,
    }


def test_start_expects_empty_handler_kept():
    """Test that an explicit empty handler list is kept, so events is sent."""
    command = Recording.start(
        Recording.options(AWS_DESTINATION), on_failure=[]
    )
    assert command["events"] == {"on_failure": []}


def test_start_expects_single_command_handler_wrapped():
    """Test that a handler given as a single command is sent as a list."""
    command = Recording.start(
        Recording.options(AWS_DESTINATION), on_finish=Calls.hangup()
    )
    assert command["events"] == {"on_finish": [{"command": "hangup"}]}


def test_stop_expects_all_fields():
    """Test that stop builds the command with all its fields."""
    assert Recording.stop("rec") == {
        "command": "stopRecording",
        "recording_name": "rec",
    }
