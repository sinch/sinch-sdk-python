import warnings
from collections.abc import Sequence
from typing import Dict, List, Optional, Union

from typing_extensions import deprecated

from sinch.core.models.internal.utils import strip_unset
from sinch.core.sentinel import UNSET, Unset, UnsetOr
from sinch.domains.voice.helpers.v2.svaml.internal.utils import as_commands
from sinch.domains.voice.api.v2.base.base_voice import BaseVoice
from sinch.domains.voice.api.v2.internal.svaml_endpoints import (
    DescribeSvamlEndpoint,
    ValidateBatchSvamlEndpoint,
    ValidateSvamlEndpoint,
)
from sinch.domains.voice.models.v2.batches.types.batch_options_dict import (
    BatchOptionsDict,
)
from sinch.domains.voice.models.v2.svaml.internal.request.describe_svaml_request import (
    DescribeSvamlRequest,
)
from sinch.domains.voice.models.v2.svaml.internal.request.validate_svaml_batch_request import (
    ValidateSvamlBatchRequest,
)
from sinch.domains.voice.models.v2.svaml.internal.request.validate_svaml_request import (
    ValidateSvamlRequest,
)
from sinch.domains.voice.models.v2.svaml.response.describe_svaml_response import (
    DescribeSvamlResponse,
)
from sinch.domains.voice.models.v2.svaml.response.validate_svaml_response import (
    ValidateSvamlResponse,
)
from sinch.domains.voice.models.v2.svaml.shared.incoming_call_response_events import (
    IncomingCallResponseEvents,
)
from sinch.domains.voice.models.v2.svaml.shared.svaml_batch_input import (
    SvamlBatchInput,
)
from sinch.domains.voice.models.v2.svaml.shared.svaml_input import SvamlInput
from sinch.domains.voice.models.v2.svaml.types.svaml_command_dict import (
    SvamlCommandDict,
)
from sinch.domains.voice.models.v2.svaml.types.validation_type import (
    ValidationType,
)


class Svaml(BaseVoice):
    def describe(
        self,
        commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]],
        call_name: UnsetOr[Optional[str]] = UNSET,
        on_hangup: UnsetOr[
            Optional[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        ] = UNSET,
        **kwargs,
    ) -> DescribeSvamlResponse:
        """
        Describe the call flow from the SVAML payload. This endpoint is useful for understanding the structure and flow of a SVAML payload without executing it. It provides a detailed description of the commands, events, and messages defined in the SVAML.

        :param commands: (required) The ordered list of SVAML commands to describe.
        :type commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        :param call_name: (optional) Name of the call.
        :type call_name: UnsetOr[Optional[str]]
        :param on_hangup: (optional) Commands to describe when the call is hung up.
        :type on_hangup: UnsetOr[Optional[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]]
        :param **kwargs: Additional parameters for the request.
        :type **kwargs: dict
        :returns: A human-readable description of the SVAML call flow.
        :rtype: DescribeSvamlResponse

        For detailed documentation, visit https://developers.sinch.com/docs/voice-2.0.
        """
        events: UnsetOr[IncomingCallResponseEvents] = UNSET
        if not isinstance(on_hangup, Unset):
            events = IncomingCallResponseEvents(
                on_hangup=as_commands(on_hangup)
            )

        request_data = DescribeSvamlRequest(
            svaml=SvamlInput(
                commands=as_commands(commands),
                **strip_unset({"call_name": call_name, "events": events}),
            ),
            **kwargs,
        )
        return self._request(DescribeSvamlEndpoint, request_data)

    @deprecated(
        "validate() is deprecated since 2.6.0; use validate_call() "
        "instead. Will be removed in 3.0."
    )
    def validate(
        self,
        commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]],
        call_name: UnsetOr[Optional[str]] = UNSET,
        on_hangup: UnsetOr[
            Optional[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        ] = UNSET,
        validation_type: UnsetOr[Optional[ValidationType]] = UNSET,
        **kwargs,
    ) -> ValidateSvamlResponse:
        """
        Validate the SVAML payload of a single call.

        .. deprecated:: 2.6.0
            Use :meth:`validate_call` instead. Will be removed in 3.0.

        :param commands: (required) The ordered list of SVAML commands to validate.
        :type commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        :param call_name: (optional) Name of the call.
        :type call_name: UnsetOr[Optional[str]]
        :param on_hangup: (optional) Commands to validate when the call is hung up.
        :type on_hangup: UnsetOr[Optional[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]]
        :param validation_type: (optional) Controls how strictly the SVAML payload is validated. If omitted, the server applies the default value `NORMAL`.
        :type validation_type: UnsetOr[Optional[ValidationType]]
        :param **kwargs: Additional parameters for the request.
        :type **kwargs: dict
        :returns: The result of the SVAML validation.
        :rtype: ValidateSvamlResponse

        For detailed documentation, visit https://developers.sinch.com/docs/voice-2.0.
        """
        warnings.warn(
            "validate() is deprecated since 2.6.0; use validate_call() "
            "instead. Will be removed in 3.0.",
            DeprecationWarning,
            stacklevel=2,
        )
        events: UnsetOr[IncomingCallResponseEvents] = UNSET
        if not isinstance(on_hangup, Unset):
            events = IncomingCallResponseEvents(
                on_hangup=as_commands(on_hangup)
            )

        svaml = SvamlInput(
            commands=as_commands(commands),
            **strip_unset({"call_name": call_name, "events": events}),
        )
        request_data = ValidateSvamlRequest(
            svaml=svaml,
            **strip_unset({"validation_type": validation_type}),
            **kwargs,
        )
        return self._request(ValidateSvamlEndpoint, request_data)

    def validate_call(
        self,
        commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]],
        call_name: UnsetOr[Optional[str]] = UNSET,
        on_hangup: UnsetOr[
            Optional[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        ] = UNSET,
        validation_type: UnsetOr[Optional[ValidationType]] = UNSET,
        **kwargs,
    ) -> ValidateSvamlResponse:
        """
        Validate the SVAML payload of a single call. This endpoint checks the structure and content of the SVAML commands of a single call to ensure they conform to the expected schema and rules. The payload is validated as it would be when placing a call.

        :param commands: (required) The ordered list of SVAML commands to validate.
        :type commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        :param call_name: (optional) Name of the call.
        :type call_name: UnsetOr[Optional[str]]
        :param on_hangup: (optional) Commands to validate when the call is hung up.
        :type on_hangup: UnsetOr[Optional[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]]
        :param validation_type: (optional) Controls how strictly the SVAML payload is validated. If omitted, the server applies the default value `NORMAL`.
        :type validation_type: UnsetOr[Optional[ValidationType]]
        :param **kwargs: Additional parameters for the request.
        :type **kwargs: dict
        :returns: The result of the SVAML validation.
        :rtype: ValidateSvamlResponse

        For detailed documentation, visit https://developers.sinch.com/docs/voice-2.0.
        """
        events: UnsetOr[IncomingCallResponseEvents] = UNSET
        if not isinstance(on_hangup, Unset):
            events = IncomingCallResponseEvents(
                on_hangup=as_commands(on_hangup)
            )

        svaml = SvamlInput(
            commands=as_commands(commands),
            **strip_unset({"call_name": call_name, "events": events}),
        )
        request_data = ValidateSvamlRequest(
            svaml=svaml,
            **strip_unset({"validation_type": validation_type}),
            **kwargs,
        )
        return self._request(ValidateSvamlEndpoint, request_data)

    def validate_batch(
        self,
        commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]],
        parameters: List[Dict[str, str]],
        batch_options: UnsetOr[Optional[BatchOptionsDict]] = UNSET,
        validation_type: UnsetOr[Optional[ValidationType]] = UNSET,
        **kwargs,
    ) -> ValidateSvamlResponse:
        """
        Validate the SVAML payload of a batch of calls. This endpoint checks the structure and content of the SVAML commands of a batch to ensure they conform to the expected schema and rules. Each parameter set is applied to the commands and the resulting commands are validated, as it would be when creating a batch.

        :param commands: (required) The ordered list of SVAML commands to execute for each call of the batch.
        :type commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        :param parameters: (required) Parameter sets for dynamic placeholders in the commands, one per call of the batch.
        :type parameters: List[Dict[str, str]]
        :param batch_options: (optional) Dispatch options for the batch (maximum calls per second, time-to-live).
        :type batch_options: UnsetOr[Optional[BatchOptionsDict]]
        :param validation_type: (optional) Controls how strictly the SVAML payload is validated. If omitted, the server applies the default value `NORMAL`.
        :type validation_type: UnsetOr[Optional[ValidationType]]
        :param **kwargs: Additional parameters for the request.
        :type **kwargs: dict
        :returns: The result of the SVAML validation.
        :rtype: ValidateSvamlResponse

        For detailed documentation, visit https://developers.sinch.com/docs/voice-2.0.
        """
        request_data = ValidateSvamlBatchRequest(
            svaml=SvamlBatchInput(
                commands=as_commands(commands),
                parameters=parameters,
                **strip_unset({"batch_options": batch_options}),
            ),
            **strip_unset({"validation_type": validation_type}),
            **kwargs,
        )
        return self._request(ValidateBatchSvamlEndpoint, request_data)
