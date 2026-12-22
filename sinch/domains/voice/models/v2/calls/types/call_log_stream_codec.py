from typing import Literal, Union

from pydantic import StrictStr

CallLogStreamCodec = Union[Literal["PCM"], StrictStr]
