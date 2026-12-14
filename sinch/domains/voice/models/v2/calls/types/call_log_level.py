from typing import Literal, Union

from pydantic import StrictStr

CallLogLevel = Union[Literal["INFO", "WARNING", "ERROR"], StrictStr]
