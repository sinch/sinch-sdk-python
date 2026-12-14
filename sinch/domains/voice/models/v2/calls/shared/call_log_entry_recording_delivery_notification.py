from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogRecordingDeliveryNotificationPayload(BaseModelConfiguration):
    message: StrictStr = Field(
        default=..., description="The content of the notification."
    )


class CallLogEntryRecordingDeliveryNotification(CallLogEntryBase):
    code: Literal["RECORDING_DELIVERY_NOTIFICATION"] = Field(default=...)
    payload: CallLogRecordingDeliveryNotificationPayload = Field(default=...)
