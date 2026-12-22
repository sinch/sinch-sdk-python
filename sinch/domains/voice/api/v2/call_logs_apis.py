from sinch.domains.voice.api.v2.base.base_voice import BaseVoice
from sinch.domains.voice.api.v2.internal.call_logs_endpoints import (
    ListCallLogsEndpoint,
)
from sinch.domains.voice.models.v2.calls.internal.request.call_id_request import (
    CallIdRequest,
)
from sinch.domains.voice.models.v2.calls.response.list_call_logs_response import (
    ListCallLogsResponse,
)


class CallLogs(BaseVoice):
    def list(self, call_id: str, **kwargs) -> ListCallLogsResponse:
        """
        Retrieve the log entries recorded for a call, oldest first. Besides the entries of the call itself, the list includes the entries of the API request that created the call and, for a call created from a batch, the batch entries.

        Entries are written asynchronously, so a call that has just ended may not have all of its entries yet. A call with no recorded logs returns an empty `logs` list.

        :param call_id: (required) The ID of the call.
        :type call_id: str
        :param **kwargs: Additional parameters for the request.
        :type **kwargs: dict
        :returns: The log entries of the call. An entry whose `code` is not known to the SDK is returned as a `SinchRawResponse`.
        :rtype: ListCallLogsResponse

        For detailed documentation, visit https://developers.sinch.com/docs/voice-2.0.
        """
        request_data = CallIdRequest(call_id=call_id, **kwargs)
        return self._request(ListCallLogsEndpoint, request_data)
