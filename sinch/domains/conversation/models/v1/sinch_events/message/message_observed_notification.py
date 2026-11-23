from typing import Optional

from pydantic import Field

from sinch.domains.conversation.sinch_events.v1.internal import SinchEvent
from sinch.domains.conversation.models.v1.sinch_events.message.message_observed_event_item import (
    MessageObservedEventItem,
)
from sinch.domains.conversation.models.v1.sinch_events.message.message_observed_origin_type import (
    MessageObservedOriginType,
)


class MessageObservedNotification(SinchEvent):
    """Notification that the business sent a message outside Conversation API (MESSAGE_OBSERVED trigger)."""

    message: Optional[MessageObservedEventItem] = Field(
        default=None,
        description="The observed message, as stored by Conversation API.",
    )
    origin: Optional[MessageObservedOriginType] = Field(
        default=None,
        description="Where the business sent the message from, for example WHATSAPP_BUSINESS_APP.",
    )
