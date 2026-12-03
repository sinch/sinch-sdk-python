from datetime import datetime
from typing import Optional

from pydantic import Field, StrictBool, StrictStr

from sinch.domains.conversation.sinch_events.v1.internal import SinchEvent
from sinch.domains.conversation.models.v1.messages.shared import (
    ChannelIdentity,
)
from sinch.domains.conversation.models.v1.messages.response.types.app_message import (
    AppMessage,
)
from sinch.domains.conversation.models.v1.messages.types.conversation_direction_type import (
    ConversationDirectionType,
)
from sinch.domains.conversation.models.v1.messages.types.processing_mode_type import (
    ProcessingModeType,
)


class MessageObservedEventItem(SinchEvent):
    """Message the business sent outside Conversation API, observed and stored by it."""

    id: Optional[StrictStr] = Field(
        default=None,
        description="The ID Conversation API gave the stored message.",
    )
    direction: Optional[ConversationDirectionType] = Field(
        default=None,
        description="The direction of the message, it's always TO_CONTACT for observed messages.",
    )
    app_message: Optional[AppMessage] = Field(
        default=None,
        description="The observed app message content (AppMessage).",
    )
    channel_identity: Optional[ChannelIdentity] = Field(
        default=None,
        description="Channel identity of the recipient.",
    )
    conversation_id: Optional[StrictStr] = Field(
        default=None,
        description="The ID of the conversation this message is part of.",
    )
    contact_id: Optional[StrictStr] = Field(
        default=None,
        description="The ID of the contact.",
    )
    metadata: Optional[StrictStr] = Field(
        default=None,
        description="Metadata specific to the underlying channel. It's empty for observed messages.",
    )
    accept_time: Optional[datetime] = Field(
        default=None,
        description="Timestamp marking when the business sent the message, as reported by the channel.",
    )
    sender_id: Optional[StrictStr] = Field(
        default=None,
        description="The sender the business sent the message from. For WhatsApp, the sender ID of the app's WhatsApp channel credentials.",
    )
    processing_mode: Optional[ProcessingModeType] = Field(
        default=None,
        description="Processing mode (CONVERSATION or DISPATCH).",
    )
    injected: Optional[StrictBool] = Field(
        default=None,
        description="Flag for whether this message was injected. It's always false for observed messages.",
    )
