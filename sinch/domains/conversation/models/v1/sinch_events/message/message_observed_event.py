from pydantic import Field

from sinch.domains.conversation.models.v1.sinch_events.conversation_sinch_event_base import (
    ConversationSinchEventBase,
)
from sinch.domains.conversation.models.v1.sinch_events.message.message_observed_notification import (
    MessageObservedNotification,
)


class MessageObservedEvent(ConversationSinchEventBase):
    """Sinch Event for MESSAGE_OBSERVED.

    The business sent a message to a contact outside Conversation API, for example from the
    WhatsApp Business App on a phone number also connected to Conversation API. Conversation API
    observed the message on the channel and stored it in the contact's conversation. The message
    was not sent again.
    """

    message_observed_notification: MessageObservedNotification = Field(
        description="The message observed notification payload.",
    )
