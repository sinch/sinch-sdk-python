from datetime import datetime
from typing import Optional

from pydantic import Field, StrictInt, StrictStr, conlist

from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)
from sinch.domains.voice.models.v2.shared.call_destination import (
    CallDestination,
)
from sinch.domains.voice.models.v2.shared.call_origin import CallOrigin
from sinch.domains.voice.models.v2.shared.money import Money
from sinch.domains.voice.models.v2.shared.received_call_header import (
    ReceivedCallHeader,
)
from sinch.domains.voice.models.v2.types.call_direction import CallDirection
from sinch.domains.voice.models.v2.types.call_reason import CallReason
from sinch.domains.voice.models.v2.types.call_result import CallResult
from sinch.domains.voice.models.v2.types.call_type import CallType
from sinch.domains.voice.models.v2.types.origination_type import (
    OriginationType,
)


class Call(BaseModelConfiguration):
    call_id: StrictStr = Field(
        default=..., alias="callId", description="The `Id` of the call."
    )
    project_id: StrictStr = Field(
        default=...,
        alias="projectId",
        description="The `Id` of the project associated with the call.",
    )
    service_id: StrictStr = Field(
        default=...,
        alias="serviceId",
        description="The ID of the service used.",
    )
    session_id: StrictStr = Field(
        default=..., alias="sessionId", description="The ID of the session."
    )
    call_name: Optional[StrictStr] = Field(
        default=None,
        alias="callName",
        description="The name identifying this call leg within the session, as assigned by the `callName` property in the `dial` command or in the SVAML response to an incoming call event.\n\nOmitted for calls that were not assigned a name. Must be 1-32 characters with no whitespace. Regex pattern: `^\\S+$`.",
    )
    bridge_name: Optional[StrictStr] = Field(
        default=None,
        alias="bridgeName",
        description="The name of the bridge the call belongs to. Omitted for calls not assigned to any bridge.",
    )
    batch_id: Optional[StrictStr] = Field(
        default=None, alias="batchId", description="The ID of the batch."
    )
    from_: Optional[CallOrigin] = Field(default=None, alias="from")
    to: Optional[CallDestination] = Field(default=None)
    start_time: datetime = Field(
        default=...,
        alias="startTime",
        description="Timestamp (RFC 3339) indicating when the call was created and call setup was initiated (start of the call attempt).",
    )
    update_time: Optional[datetime] = Field(
        default=None,
        alias="updateTime",
        description="Timestamp (RFC 3339) indicating when the call was last updated.\n\nOmitted if no updates were performed on this call.",
    )
    call_type: CallType = Field(default=..., alias="callType")
    direction: CallDirection = Field(default=...)
    answer_time: Optional[datetime] = Field(
        default=None,
        alias="answerTime",
        description="Timestamp (RFC 3339) indicating when the call was answered.\n\nOmitted if the call was not answered.",
    )
    end_time: Optional[datetime] = Field(
        default=None,
        alias="endTime",
        description="Timestamp (RFC 3339) indicating when the call ended.\n\nOmitted for ongoing calls.",
    )
    call_duration_seconds: Optional[StrictInt] = Field(
        default=None,
        alias="callDurationSeconds",
        description="Duration of the call in seconds",
    )
    call_result: CallResult = Field(default=..., alias="callResult")
    call_reason: Optional[CallReason] = Field(default=None, alias="callReason")
    origination_type: OriginationType = Field(
        default=..., alias="originationType"
    )
    call_rate: Money = Field(
        default=...,
        alias="callRate",
        description="The rate charged for this call, expressed as a monetary amount per minute in the specified currency.",
    )
    call_headers: Optional[conlist(ReceivedCallHeader)] = Field(
        default=None,
        alias="callHeaders",
        description="Custom SIP headers received with an inbound SIP call: the `X-` headers the caller put on the `INVITE`, in the order they were received. The same key can appear more than once.\n\nOnly custom headers are included. Standard SIP headers, such as `From`, `To` or `Via`, and the `X-` headers added by the Sinch platform are left out. Of the custom headers, only the first 16 whose key and value are each at most 255 characters long are included.\n\nPresent only in sinch events of inbound SIP calls that carried custom headers, not returned for other calls. If no header value was provided in the original request, `value` is an empty string.",
    )
    call_resource_url: StrictStr = Field(
        default=...,
        alias="callResourceUrl",
        description="Absolute URI to this call resource. Use this URL to retrieve the call details",
    )
