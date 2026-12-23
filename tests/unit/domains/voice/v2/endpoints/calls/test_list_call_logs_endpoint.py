import pytest

from tests.conftest import json_http_response
from sinch.core.models.sinch_raw_response import SinchRawResponse
from sinch.domains.voice.api.v2.exceptions import VoiceException
from sinch.domains.voice.api.v2.internal.call_logs_endpoints import (
    ListCallLogsEndpoint,
)
from sinch.domains.voice.models.v2.calls.internal.request.call_id_request import (
    CallIdRequest,
)
from sinch.domains.voice.models.v2.calls.response.list_call_logs_response import (
    ListCallLogsResponse,
)
from sinch.domains.voice.models.v2.calls.shared import (
    CallLogEntryCallAnswered,
    CallLogEntryCalloutApiResponse,
)

ENVELOPE = {
    "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
    "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
    "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
    "logLevel": "INFO",
}


@pytest.fixture
def request_data():
    return CallIdRequest(call_id="01ARZ3NDEKTSV4RRFFQ69G5FAA")


@pytest.fixture
def endpoint(request_data):
    return ListCallLogsEndpoint("test_project_id", request_data)


@pytest.fixture
def mock_response():
    return json_http_response(
        status=200,
        body={
            "logs": [
                {
                    **ENVELOPE,
                    "eventTime": "2026-01-01T12:00:00.054Z",
                    "code": "CALLOUT_API_RESPONSE",
                    "message": "Callout API response",
                    "payload": {
                        "body": '{"callId":"01AN4Z07BY79KA1307SR9X4MVD"}',
                        "responseCode": 200,
                        "responseTimeMs": 42,
                    },
                },
                {
                    **ENVELOPE,
                    "eventTime": "2026-01-01T12:00:05.000Z",
                    "code": "CALL_ANSWERED",
                    "message": "Call answered",
                    "payload": {},
                },
                {
                    **ENVELOPE,
                    "eventTime": "2026-01-01T12:00:06.000Z",
                    "code": "A_FUTURE_CODE",
                    "message": "A future entry",
                    "payload": {"detail": "unknown"},
                },
            ]
        },
        headers={"Content-Type": "application/json"},
    )


@pytest.fixture
def mock_error_response():
    return json_http_response(
        status=404,
        body={
            "type": "https://api.sinch.com/docs/errors/not-found",
            "title": "Not Found",
            "detail": "The requested resource was not found.",
            "instance": "/v2/projects/5c5bf2b1-35ae-4825-ab89-457e07bb60e6/calls/01ARZ3NDEKTSV4RRFFQ69G5FAA/logs",
        },
        headers={"Content-Type": "application/problem+json"},
    )


def test_build_url_expects_correct_url(endpoint, mock_sinch_client_voice):
    """Test that the URL is built correctly, including the call_id path param."""
    assert endpoint.build_url(mock_sinch_client_voice) == (
        "https://voice.api.sinch.com/v2/projects/test_project_id/calls/01ARZ3NDEKTSV4RRFFQ69G5FAA/logs"
    )


def test_request_body_expects_no_body(endpoint):
    """Test that a GET endpoint with only a path param produces no body."""
    assert endpoint.build_body() is None


def test_handle_response_expects_correct_mapping(endpoint, mock_response):
    """Test that the response is parsed and each entry is resolved by its code."""
    parsed_response = endpoint.handle_response(mock_response)

    assert isinstance(parsed_response, ListCallLogsResponse)
    assert isinstance(parsed_response.logs[0], CallLogEntryCalloutApiResponse)
    assert parsed_response.logs[0].payload.response_code == 200
    assert isinstance(parsed_response.logs[1], CallLogEntryCallAnswered)


def test_handle_response_expects_raw_response_for_unknown_code(
    endpoint, mock_response
):
    """Test that an entry with a code unknown to the SDK does not fail the call."""
    parsed_response = endpoint.handle_response(mock_response)

    assert isinstance(parsed_response.logs[2], SinchRawResponse)


def test_handle_response_expects_empty_logs_when_call_has_none(endpoint):
    """Test that a call with no recorded logs returns an empty list."""
    response = json_http_response(
        status=200,
        body={"logs": []},
        headers={"Content-Type": "application/json"},
    )

    assert endpoint.handle_response(response).logs == []


def test_handle_response_expects_voice_exception_on_error(
    endpoint, mock_error_response
):
    """Test that VoiceException is raised when the server returns an error."""
    with pytest.raises(VoiceException) as exc_info:
        endpoint.handle_response(mock_error_response)

    assert str(exc_info.value) == (
        "Not Found: The requested resource was not found."
    )
    assert exc_info.value.is_from_server is True
    assert exc_info.value.http_response.status == 404
