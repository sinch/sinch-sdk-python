from typing import Dict, Optional

from pydantic import Field, StrictStr, conlist

from sinch.domains.voice.models.v2.batches.shared.batch_options import (
    BatchOptions,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)
from sinch.domains.voice.models.v2.svaml.shared.svaml_command import (
    SvamlCommand,
)


class SvamlBatchInput(BaseModelConfiguration):
    commands: conlist(SvamlCommand) = Field(
        default=...,
        description="The ordered list of SVAML commands to execute for each call of the batch. Contains at least one command.",
    )
    parameters: conlist(Dict[StrictStr, StrictStr]) = Field(
        default=...,
        description="Values applied to the commands, one set per call of the batch.",
    )
    batch_options: Optional[BatchOptions] = Field(
        default=None,
        alias="batchOptions",
        description="Dispatch options for the batch.",
    )
