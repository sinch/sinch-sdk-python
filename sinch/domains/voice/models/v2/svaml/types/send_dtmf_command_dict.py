from typing import Literal, TypedDict

from typing_extensions import NotRequired


class SendDtmfCommandDict(TypedDict):
    command: Literal["sendDtmf"]
    sequence: str
    call_name: NotRequired[str]
