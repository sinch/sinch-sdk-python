from typing import Literal, Union

from pydantic import StrictStr

CallLogCallType = Union[
    Literal["PHONE", "SIP", "VOICE_RELAY", "STREAM", "SERVER"], StrictStr
]
