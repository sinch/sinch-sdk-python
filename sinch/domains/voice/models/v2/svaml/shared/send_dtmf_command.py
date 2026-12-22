from typing import Literal, Optional

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class SendDtmfCommand(BaseModelConfiguration):
    command: Literal["sendDtmf"] = Field(
        default=..., description="Send DTMF tones."
    )
    sequence: StrictStr = Field(
        default=...,
        description="A single or multiple DTMF tones. Valid tones are the digits `0`-`9`, `*` and `#`.\n\nThe character `w` adds a 500 ms delay before the next tone in the sequence. Multiple `w` characters can be combined to create longer delays, e.g. `ww` adds a 1000 ms delay. The total number of `w` characters in a sequence must not exceed 10.\n\nThe sequence must be between 1 and 30 characters long, including `w` characters, and must contain at least one DTMF tone. A sequence consisting only of `w` characters is not valid. Regex pattern: `^(?=.*[0-9*#])(?:[0-9*#]*w){0,10}[0-9*#]*$`.",
    )
    call_name: Optional[StrictStr] = Field(
        default=None,
        alias="callName",
        description="Name of the call leg to send the tones to, as set by `callName` in the `dial` command.\n\nIf omitted, the tones are sent to the current call leg. Must be 1-32 characters, with no whitespace. Regex pattern: `^\\S+$`.",
    )
