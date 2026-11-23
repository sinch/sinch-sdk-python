from typing import Literal, Union
from pydantic import StrictStr


MessageObservedOriginType = Union[
    Literal["WHATSAPP_BUSINESS_APP"],
    StrictStr,
]
