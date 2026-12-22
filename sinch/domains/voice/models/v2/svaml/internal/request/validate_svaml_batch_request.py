from typing import Optional

from pydantic import Field

from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)
from sinch.domains.voice.models.v2.svaml.shared.svaml_batch_input import (
    SvamlBatchInput,
)
from sinch.domains.voice.models.v2.svaml.types.validation_type import (
    ValidationType,
)


class ValidateSvamlBatchRequest(BaseModelConfiguration):
    svaml: SvamlBatchInput = Field(
        default=...,
        description="The SVAML Batch payload to validate. Each parameter set is applied to the commands and the resulting commands are validated. A payload with an empty `commands` array is rejected with `400`.",
    )
    validation_type: Optional[ValidationType] = Field(
        default=None,
        alias="validationType",
        description="Controls how strictly the SVAML payload is validated. If omitted, the server applies the default value `NORMAL`.",
    )
