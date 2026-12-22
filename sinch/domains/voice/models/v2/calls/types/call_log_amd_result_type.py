from typing import Literal, Union

from pydantic import StrictStr

CallLogAmdResultType = Union[Literal["HUMAN", "MACHINE", "UNKNOWN"], StrictStr]
