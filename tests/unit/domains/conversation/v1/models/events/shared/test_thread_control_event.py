import pytest
from pydantic import ValidationError

from sinch.domains.conversation.models.v1.events.shared.thread_control_event import (
    ThreadControlEvent,
)


def test_thread_control_event_expects_parsed_input():
    """Test that the model correctly parses a full valid input."""
    model = ThreadControlEvent(
        action="THREAD_CONTROL_ACTION_PASS",
        target_role="THREAD_CONTROL_ROLE_AI_AGENT",
        metadata="handover from bot",
    )

    assert model.action == "THREAD_CONTROL_ACTION_PASS"
    assert model.target_role == "THREAD_CONTROL_ROLE_AI_AGENT"
    assert model.metadata == "handover from bot"

    # Asserting aliases on dump by alias
    alias_dump = model.model_dump(mode="json", by_alias=True, exclude_none=True)
    assert alias_dump == {
        "action": "THREAD_CONTROL_ACTION_PASS",
        "target_role": "THREAD_CONTROL_ROLE_AI_AGENT",
        "metadata": "handover from bot",
    }


def test_thread_control_event_expects_optionals_default_to_none():
    """Test that target_role and metadata default to None."""
    model = ThreadControlEvent(action="THREAD_CONTROL_ACTION_TAKE")

    assert model.target_role is None
    assert model.metadata is None


def test_thread_control_event_expects_unknown_enum_values_accepted():
    """Test that action and target_role accept values added to the API later."""
    model = ThreadControlEvent(
        action="THREAD_CONTROL_ACTION_NEW", target_role="THREAD_CONTROL_ROLE_NEW"
    )

    assert model.action == "THREAD_CONTROL_ACTION_NEW"
    assert model.target_role == "THREAD_CONTROL_ROLE_NEW"


def test_thread_control_event_expects_validation_error_for_missing_required():
    """Test that action is required."""
    with pytest.raises(ValidationError):
        ThreadControlEvent()
