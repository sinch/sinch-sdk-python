from typing import Literal, Union

from pydantic import StrictStr

CallLogCallEndResult = Union[
    Literal[
        "COMPLETED", "BUSY", "REJECTED", "NOT_ANSWERED", "CANCELLED", "FAILED"
    ],
    StrictStr,
]
