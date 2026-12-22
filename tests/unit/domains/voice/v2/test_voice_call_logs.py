from sinch.domains.voice import Voice
from sinch.domains.voice.api.v2.call_logs_apis import CallLogs
from sinch.domains.voice.api.v2.internal.call_logs_endpoints import (
    ListCallLogsEndpoint,
)
from sinch.domains.voice.models.v2.calls.internal.request.call_id_request import (
    CallIdRequest,
)
from sinch.domains.voice.models.v2.calls.response.list_call_logs_response import (
    ListCallLogsResponse,
)


def test_voice_v2_calls_expects_logs_subresource(mock_sinch_client_voice):
    """Test that the calls API exposes the logs sub-resource."""
    assert isinstance(Voice(mock_sinch_client_voice).v2.calls.logs, CallLogs)


def test_call_logs_list_expects_correct_request(
    mock_sinch_client_voice, mocker
):
    """Test that call_id is mapped onto the request model."""
    mock_sinch_client_voice.configuration.transport.request.return_value = (
        ListCallLogsResponse(logs=[])
    )
    spy = mocker.spy(ListCallLogsEndpoint, "__init__")

    response = Voice(mock_sinch_client_voice).v2.calls.logs.list(
        call_id="01ARZ3NDEKTSV4RRFFQ69G5FAA"
    )

    spy.assert_called_once()
    _, kwargs = spy.call_args
    request_data = kwargs["request_data"]
    assert kwargs["project_id"] == "test_project_id"
    assert isinstance(request_data, CallIdRequest)
    assert request_data.call_id == "01ARZ3NDEKTSV4RRFFQ69G5FAA"
    assert isinstance(response, ListCallLogsResponse)
    mock_sinch_client_voice.configuration.transport.request.assert_called_once()
