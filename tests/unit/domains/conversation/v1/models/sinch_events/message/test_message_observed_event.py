from datetime import datetime, timezone

import pytest
from pydantic import ValidationError

from sinch.domains.conversation.models.v1.sinch_events.message.message_observed_event import (
    MessageObservedEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.message.message_observed_event_item import (
    MessageObservedEventItem,
)
from sinch.domains.conversation.models.v1.sinch_events.message.message_observed_notification import (
    MessageObservedNotification,
)


def test_message_observed_event_expects_parsed_input():
    """Test that the model correctly parses a full valid input."""
    model = MessageObservedEvent(
        app_id="app-1",
        project_id="project-1",
        message_observed_notification={
            "message": {
                "id": "message-1",
                "direction": "TO_CONTACT",
                "app_message": {"text_message": {"text": "Hi"}},
                "channel_identity": {"channel": "WHATSAPP", "identity": "46732000000"},
                "conversation_id": "conversation-1",
                "contact_id": "contact-1",
                "metadata": "",
                "accept_time": "2026-11-19T15:29:07Z",
                "sender_id": "sender-1",
                "processing_mode": "CONVERSATION",
                "injected": False,
            },
            "origin": "WHATSAPP_BUSINESS_APP",
        },
    )

    assert model.app_id == "app-1"
    assert model.project_id == "project-1"
    notification = model.message_observed_notification
    assert isinstance(notification, MessageObservedNotification)
    assert notification.origin == "WHATSAPP_BUSINESS_APP"
    message = notification.message
    assert isinstance(message, MessageObservedEventItem)
    assert message.id == "message-1"
    assert message.direction == "TO_CONTACT"
    assert message.app_message.text_message.text == "Hi"
    assert message.channel_identity.channel == "WHATSAPP"
    assert message.channel_identity.identity == "46732000000"
    assert message.conversation_id == "conversation-1"
    assert message.contact_id == "contact-1"
    assert message.metadata == ""
    assert message.accept_time == datetime(2026, 11, 19, 15, 29, 7, tzinfo=timezone.utc)
    assert message.sender_id == "sender-1"
    assert message.processing_mode == "CONVERSATION"
    assert message.injected is False

    # Asserting aliases on dump by alias
    alias_dump = model.model_dump(mode="json", by_alias=True, exclude_none=True)
    assert alias_dump["message_observed_notification"]["origin"] == (
        "WHATSAPP_BUSINESS_APP"
    )
    assert alias_dump["message_observed_notification"]["message"]["app_message"] == {
        "text_message": {"text": "Hi"}
    }


def test_message_observed_event_expects_unknown_origin_accepted():
    """Test that an origin value unknown to the SDK is kept as a string."""
    model = MessageObservedEvent(
        app_id="app-1",
        project_id="project-1",
        message_observed_notification={"origin": "SOME_FUTURE_ORIGIN"},
    )

    assert model.message_observed_notification.origin == "SOME_FUTURE_ORIGIN"
    assert model.message_observed_notification.message is None


def test_message_observed_event_expects_validation_error_for_missing_required():
    """Test that app_id, project_id and message_observed_notification are required."""
    with pytest.raises(ValidationError):
        MessageObservedEvent()
