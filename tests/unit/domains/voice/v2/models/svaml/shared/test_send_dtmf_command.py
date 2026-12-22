import pytest
from pydantic import ValidationError

from sinch.domains.voice.models.v2.svaml.shared.send_dtmf_command import (
    SendDtmfCommand,
)


def test_send_dtmf_command_expects_parsed_input():
    """Test that the model correctly parses a full valid input."""
    model = SendDtmfCommand(
        command="sendDtmf", sequence="1w2w3#", call_name="origin"
    )

    assert model.command == "sendDtmf"
    assert model.sequence == "1w2w3#"
    assert model.call_name == "origin"

    # Asserting aliases on dump by alias
    alias_dump = model.model_dump(by_alias=True, exclude_none=True)
    assert alias_dump == {
        "command": "sendDtmf",
        "sequence": "1w2w3#",
        "callName": "origin",
    }


def test_send_dtmf_command_expects_optional_call_name_defaults_to_none():
    """Test that the optional call_name field defaults to None."""
    model = SendDtmfCommand(command="sendDtmf", sequence="123")

    assert model.call_name is None


def test_send_dtmf_command_expects_validation_error_for_missing_required():
    """Test that command and sequence are required."""
    with pytest.raises(ValidationError):
        SendDtmfCommand(command="sendDtmf")
    with pytest.raises(ValidationError):
        SendDtmfCommand(sequence="123")
