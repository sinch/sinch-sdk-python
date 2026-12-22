from typing import Literal, Union

from pydantic import StrictStr

CallLogIncomingCallType = Union[Literal["PHONE", "SIP"], StrictStr]
