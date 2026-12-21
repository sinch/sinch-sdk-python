from typing import Optional

from pydantic import Field, StrictStr

from sinch.domains.conversation.models.v1.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)
from sinch.domains.conversation.models.v1.events.types.thread_control_action_type import (
    ThreadControlActionType,
)
from sinch.domains.conversation.models.v1.events.types.thread_control_role_type import (
    ThreadControlRoleType,
)


class ThreadControlEvent(BaseModelConfiguration):
    """
    Passes, takes, or releases control of the conversation thread with a
    contact. Only supported on WhatsApp.
    """

    action: ThreadControlActionType = Field(
        default=...,
        description="The thread control action to perform.\n\n- `THREAD_CONTROL_ACTION_PASS`: Passes control of the thread to the responder with the `target_role`. Your app must own the thread. If `target_role` is not set, WhatsApp uses its default role, which is the escalation responder.\n- `THREAD_CONTROL_ACTION_TAKE`: Takes control of the thread from its current owner.\n- `THREAD_CONTROL_ACTION_RELEASE`: Releases control of the thread, returning the thread to an idle state.",
    )
    target_role: Optional[ThreadControlRoleType] = Field(
        default=None,
        description="The role of the responder that receives control of the thread. Only valid with `THREAD_CONTROL_ACTION_PASS`.\n\n- `THREAD_CONTROL_ROLE_AI_AGENT`: An AI agent responder, such as Meta's Business Agent.\n- `THREAD_CONTROL_ROLE_CTWA`: The responder for Click-to-WhatsApp (CTWA) ads.\n- `THREAD_CONTROL_ROLE_CUSTOMER_SERVICE`: A customer service responder.\n- `THREAD_CONTROL_ROLE_ESCALATION`: An escalation responder, such as a human agent.\n- `THREAD_CONTROL_ROLE_MARKETING`: A marketing responder.\n- `THREAD_CONTROL_ROLE_UTILITY`: A utility responder, such as one that sends transactional notifications.",
    )
    metadata: Optional[StrictStr] = Field(
        default=None,
        description="Free-form data forwarded as-is to the responder that is notified about the handover. Must be at most 2000 characters.",
    )
