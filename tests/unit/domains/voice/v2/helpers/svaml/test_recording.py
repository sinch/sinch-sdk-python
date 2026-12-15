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
