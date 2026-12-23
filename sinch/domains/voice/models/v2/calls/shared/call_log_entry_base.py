from datetime import datetime
from typing import Optional

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.types.call_log_level import (
    CallLogLevel,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogEntryBase(BaseModelConfiguration):
    call_id: StrictStr = Field(
        default=..., alias="callId", description="The ID of the call."
    )
    service_id: Optional[StrictStr] = Field(
        default=None,
        alias="serviceId",
        description="The ID of the service the call belongs to. Omitted when not recorded for the call.",
    )
    session_id: Optional[StrictStr] = Field(
        default=None,
        alias="sessionId",
        description="The ID of the session the call belongs to. Omitted when not recorded for the call.",
    )
    event_time: datetime = Field(
        default=...,
        alias="eventTime",
        description="When the event occurred (UTC, RFC 3339), as stamped by the producing service.",
    )
    log_level: CallLogLevel = Field(
        default=...,
        alias="logLevel",
        description="The severity of a log entry.",
    )
    message: StrictStr = Field(
        default=...,
        description="A short human-readable message describing the entry. Fixed per `code`; do not parse.",
    )
