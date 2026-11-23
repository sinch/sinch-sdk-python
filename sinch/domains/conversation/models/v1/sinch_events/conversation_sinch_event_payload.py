from typing import Annotated, Union
from sinch.core.models.internal.unions import ResolveUnion

from sinch.domains.conversation.models.v1.sinch_events.conversation_sinch_event_base import (
    ConversationSinchEventBase,
)
from sinch.domains.conversation.models.v1.sinch_events.delivery.message_delivery_receipt_event import (
    MessageDeliveryReceiptEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.message.message_inbound_event import (
    MessageInboundEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.message.message_submit_event import (
    MessageSubmitEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.message.message_observed_event import (
    MessageObservedEvent,
)

from sinch.domains.conversation.models.v1.sinch_events.smart_conversations.message_inbound_smart_conversation_redaction_event import (
    MessageInboundSmartConversationRedactionEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.inbound.event_inbound_event import (
    EventInboundEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.delivery.event_delivery_receipt_event import (
    EventDeliveryReceiptEvent,
)

from sinch.domains.conversation.models.v1.sinch_events.conversation.conversation_start_event import (
    ConversationStartEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.conversation.conversation_stop_event import (
    ConversationStopEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.conversation.conversation_delete_event import (
    ConversationDeleteEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.contact.contact_create_event import (
    ContactCreateEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.contact.contact_delete_event import (
    ContactDeleteEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.contact.contact_update_event import (
    ContactUpdateEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.contact.contact_merge_event import (
    ContactMergeEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.contact.contact_identities_duplication_event import (
    ContactIdentitiesDuplicationEvent,
)

from sinch.domains.conversation.models.v1.sinch_events.capability.capability_event import (
    CapabilityEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.opt_in_out.opt_in_event import (
    OptInEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.opt_in_out.opt_out_event import (
    OptOutEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.channel.channel_event import (
    ChannelEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.record.record_notification_event import (
    RecordNotificationEvent,
)
from sinch.domains.conversation.models.v1.sinch_events.unsupported.unsupported_sinch_event import (
    UnsupportedSinchEvent,
)

from sinch.domains.conversation.models.v1.sinch_events.smart_conversations.smart_conversations_event import (
    SmartConversationsEvent,
)


ConversationSinchEventPayload = Annotated[
    Union[
        MessageDeliveryReceiptEvent,
        MessageInboundEvent,
        MessageSubmitEvent,
        MessageObservedEvent,
        MessageInboundSmartConversationRedactionEvent,
        EventInboundEvent,
        EventDeliveryReceiptEvent,
        ConversationStartEvent,
        ConversationStopEvent,
        ConversationDeleteEvent,
        ContactCreateEvent,
        ContactDeleteEvent,
        ContactUpdateEvent,
        ContactMergeEvent,
        ContactIdentitiesDuplicationEvent,
        CapabilityEvent,
        OptInEvent,
        OptOutEvent,
        ChannelEvent,
        RecordNotificationEvent,
        UnsupportedSinchEvent,
        SmartConversationsEvent,
        ConversationSinchEventBase,
    ],
    ResolveUnion(fallback=ConversationSinchEventBase),
]
