from typing import Literal, Optional

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class BridgeCallCommand(BaseModelConfiguration):
    command: Literal["bridgeCall"] = Field(
        default="bridgeCall", description="Command to add the call to a bridge"
    )
    bridge_name: StrictStr = Field(
        default=...,
        alias="bridgeName",
        description="Name of the bridge to join. If no bridge with this name exists in the session, a new one is created automatically.",
    )
    call_name: Optional[StrictStr] = Field(
        default=None,
        alias="callName",
        description="Name of the call leg to add to the bridge, as set by `callName` in the `dial` command.\n\nIf omitted, the current call leg is added to the bridge. Must be 1-32 characters, with no whitespace. Regex pattern: `^\\S+$`.",
    )
