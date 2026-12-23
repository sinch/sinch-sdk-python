import pytest
from pydantic import ValidationError

from sinch.domains.voice.models.v2.shared.received_call_header import (
    ReceivedCallHeader,
)


def test_received_call_header_expects_parsed_input():
    """Test that ReceivedCallHeader parses key and value."""
    model = ReceivedCallHeader(key="X-Correlation-Id", value="12345")

    assert model.key == "X-Correlation-Id"
    assert model.value == "12345"
    assert model.model_dump(by_alias=True) == {
        "key": "X-Correlation-Id",
        "value": "12345",
    }


def test_received_call_header_expects_empty_value_accepted():
    """Test that an empty value is accepted."""
    model = ReceivedCallHeader(key="X-Customer-Tier", value="")

    assert model.value == ""


def test_received_call_header_expects_value_required():
    """Test that value is required, unlike CallHeader."""
    with pytest.raises(ValidationError):
        ReceivedCallHeader(key="X-Correlation-Id")
