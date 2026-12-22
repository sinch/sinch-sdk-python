from typing import Literal, Optional

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogPatchApiRequestPayload(BaseModelConfiguration):
    call_name: Optional[StrictStr] = Field(
        default=None,
        alias="callName",
        description="The name of the call leg the request applies to. Absent when the request targets a call by identifier.",
    )
    call_id: Optional[StrictStr] = Field(
        default=None,
        alias="callId",
        description="The identifier of the call the request applies to. Absent when the request targets a call by name.",
    )
    body: StrictStr = Field(
        default=..., description="The body of the patch API request."
    )


class CallLogEntryPatchApiRequest(CallLogEntryBase):
    code: Literal["PATCH_API_REQUEST"] = Field(default=...)
    payload: CallLogPatchApiRequestPayload = Field(default=...)
