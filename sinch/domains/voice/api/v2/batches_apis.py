from collections.abc import Sequence
from typing import Dict, List, Optional, Union

from sinch.core.models.internal.utils import strip_unset
from sinch.core.sentinel import UNSET, UnsetOr
from sinch.domains.voice.helpers.v2.svaml.internal.utils import as_commands
from sinch.domains.voice.api.v2.base.base_voice import BaseVoice
from sinch.domains.voice.api.v2.internal.batches_endpoints import (
    GetBatchCallSummaryEndpoint,
    GetBatchDetailsEndpoint,
    StartBatchEndpoint,
    StopBatchProcessingEndpoint,
)
from sinch.domains.voice.models.v2.batches.internal.request.batch_id_request import (
    BatchIdRequest,
)
from sinch.domains.voice.models.v2.batches.internal.request.start_batch_request import (
    StartBatchRequest,
)
from sinch.domains.voice.models.v2.batches.response.batch_details_response import (
    BatchDetailsResponse,
)
from sinch.domains.voice.models.v2.batches.response.batch_stop_response import (
    BatchStopResponse,
)
from sinch.domains.voice.models.v2.batches.response.batch_summary_response import (
    BatchSummaryResponse,
)
from sinch.domains.voice.models.v2.batches.response.start_batch_response import (
    StartBatchResponse,
)
from sinch.domains.voice.models.v2.batches.types.batch_options_dict import (
    BatchOptionsDict,
)
from sinch.domains.voice.models.v2.svaml.types.svaml_command_dict import (
    SvamlCommandDict,
)


class Batches(BaseVoice):
    def start(
        self,
        commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]],
        parameters: List[Dict[str, str]],
        service_id: Optional[str] = None,
        batch_options: UnsetOr[Optional[BatchOptionsDict]] = UNSET,
        idempotency_key: UnsetOr[Optional[str]] = UNSET,
        **kwargs,
    ) -> StartBatchResponse:
        """
        Create a batch of outbound call sessions, associated to the project's default service or to the service specified in the `serviceId` query parameter.

        The request contains a single set of SVAML commands describing the call flow, together with one `parameters` entry per call session to queue. Placeholders in the commands (prefixed with `@`) are substituted with the values of the matching `parameters` entry, so each session can be personalized without changing the command structure.

        Each parameter set is applied to the commands and the resulting commands are validated. If no parameter set produces valid commands, the request is rejected with `400`. Otherwise the batch is accepted and only the sessions with valid commands are queued. Each parameter set that produced invalid commands (for example a placeholder that resolves to an invalid phone number) is recorded as a session in the `FAILED` state, with its parameters and no calls. `FAILED` sessions are counted in the summary's `failed` count and listed in the batch details. To find invalid parameter sets before creating a batch, use :meth:`sinch.domains.voice.api.v2.svaml_apis.Svaml.validate_batch`.

        Queued sessions are initiated asynchronously, paced according to `batch_options`.

        :param commands: (required) SVAML commands describing the call flow.
        :type commands: Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        :param parameters: (required) Parameter sets for dynamic placeholders in the commands. Each entry queues one call session.
        :type parameters: List[Dict[str, str]]
        :param service_id: (optional) The ID of the service to use for the batch. If omitted, the project's default service is used.
        :type service_id: Optional[str]
        :param batch_options: (optional) Options controlling how the batch is processed (maximum calls per second, time-to-live).
        :type batch_options: UnsetOr[Optional[BatchOptionsDict]]
        :param **kwargs: Additional parameters for the request.
        :type **kwargs: dict
        :returns: The created batch. Identifiers of the individual call sessions are retrieved with :meth:`get_details`.
        :rtype: StartBatchResponse

        For detailed documentation, visit https://developers.sinch.com/docs/voice-2.0.
        """
        request_data = StartBatchRequest(
            commands=as_commands(commands),
            parameters=parameters,
            service_id=service_id,
            **strip_unset(
                {
                    "batch_options": batch_options,
                    "idempotency_key": idempotency_key,
                }
            ),
            **kwargs,
        )
        return self._request(StartBatchEndpoint, request_data)

    def get(self, batch_id: str, **kwargs) -> BatchSummaryResponse:
        """
        Retrieve a summary of a batch: how many of its call sessions are queued, in progress, completed, expired and failed. For the state of each session, use :meth:`get_details`.

        :param batch_id: (required) The ID of the batch.
        :type batch_id: str
        :param **kwargs: Additional parameters for the request.
        :type **kwargs: dict
        :returns: The batch summary.
        :rtype: BatchSummaryResponse

        For detailed documentation, visit https://developers.sinch.com/docs/voice-2.0.
        """
        request_data = BatchIdRequest(batch_id=batch_id, **kwargs)
        return self._request(GetBatchCallSummaryEndpoint, request_data)

    def get_details(self, batch_id: str, **kwargs) -> BatchDetailsResponse:
        """
        Retrieve per-session details for a batch, including the current state of each call session in the batch.

        Use this endpoint when individual session-level visibility is needed (for example, to inspect which sessions are `QUEUED`, `IN_PROGRESS`, `COMPLETED`, `EXPIRED` or `FAILED`). Every session in the batch is returned, including `EXPIRED` sessions, which were never initiated because the batch TTL elapsed or the batch was stopped, and `FAILED` sessions, whose parameter set produced invalid commands.

        :param batch_id: (required) The ID of the batch.
        :type batch_id: str
        :param **kwargs: Additional parameters for the request.
        :type **kwargs: dict
        :returns: The per-session batch details.
        :rtype: BatchDetailsResponse

        For detailed documentation, visit https://developers.sinch.com/docs/voice-2.0.
        """
        request_data = BatchIdRequest(batch_id=batch_id, **kwargs)
        return self._request(GetBatchDetailsEndpoint, request_data)

    def stop(self, batch_id: str, **kwargs) -> BatchStopResponse:
        """
        Stop processing a batch of call sessions. This will prevent any queued calls in the batch from being initiated. Calls that are already in progress will not be affected and will continue until completion.

        :param batch_id: (required) The ID of the batch.
        :type batch_id: str
        :param **kwargs: Additional parameters for the request.
        :type **kwargs: dict
        :returns: The state of the batch processing cancellation request.
        :rtype: BatchStopResponse

        For detailed documentation, visit https://developers.sinch.com/docs/voice-2.0.
        """
        request_data = BatchIdRequest(batch_id=batch_id, **kwargs)
        return self._request(StopBatchProcessingEndpoint, request_data)
