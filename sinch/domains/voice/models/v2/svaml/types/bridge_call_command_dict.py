from typing import Literal, TypedDict

from typing_extensions import NotRequired


class BridgeCallCommandDict(TypedDict):
    command: Literal["bridgeCall"]
    bridge_name: str
    call_name: NotRequired[str]
