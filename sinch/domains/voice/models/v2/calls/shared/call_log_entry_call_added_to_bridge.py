from typing import Literal

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.calls.shared.call_log_entry_base import (
    CallLogEntryBase,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class CallLogCallAddedToBridgePayload(BaseModelConfiguration):
    bridge_name: StrictStr = Field(
        default=...,
        alias="bridgeName",
        description="The name of the bridge the call was added to.",
    )


class CallLogEntryCallAddedToBridge(CallLogEntryBase):
    code: Literal["CALL_ADDED_TO_BRIDGE"] = Field(default=...)
    payload: CallLogCallAddedToBridgePayload = Field(default=...)
