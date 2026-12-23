from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class ReceivedCallHeader(BaseModelConfiguration):
    key: StrictStr = Field(
        default=...,
        description="Name of the header, as received.",
    )
    value: StrictStr = Field(
        default=...,
        description="Value of the header, as received.",
    )
