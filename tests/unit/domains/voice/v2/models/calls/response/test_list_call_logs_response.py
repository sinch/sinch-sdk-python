import pytest

from sinch.core.models.internal.unions import parses_response
from sinch.core.models.sinch_raw_response import SinchRawResponse
from sinch.domains.voice.models.v2.calls.response.list_call_logs_response import (
    ListCallLogsResponse,
)
from sinch.domains.voice.models.v2.calls.shared import (
    CallLogEntryCalloutApiRequest,
    CallLogEntryCalloutApiResponse,
    CallLogEntryAmdCommandExecuted,
    CallLogEntryAmdResult,
    CallLogEntryAmdBeep,
    CallLogEntryCallIncoming,
    CallLogEntryCallInitiated,
    CallLogEntryDialing,
    CallLogEntryCallAnswered,
    CallLogEntryCallEnded,
    CallLogEntryCallFailed,
    CallLogEntryCallFlowPaused,
    CallLogEntryRecordingStarted,
    CallLogEntryRecordingFinished,
    CallLogEntryRecordingFailed,
    CallLogEntryRecordingNotFound,
    CallLogEntryRecordingStopped,
    CallLogEntryRecordingDelivered,
    CallLogEntryRecordingDeliveryFailed,
    CallLogEntryRecordingProcessingRetry,
    CallLogEntryTranscriptionDelivered,
    CallLogEntryTranscriptionDeliveryFailed,
    CallLogEntryTranscriptionProcessingRetry,
    CallLogEntryRecordingDeliveryNotification,
    CallLogEntryTtsPlayback,
    CallLogEntryTtsPlaybackFailed,
    CallLogEntryExternalMediaPlayback,
    CallLogEntryExternalMediaPlaybackFailed,
    CallLogEntryExternalMediaDownloaded,
    CallLogEntryExternalMediaCacheHit,
    CallLogEntryPlaybackStopped,
    CallLogEntryEventRequestSent,
    CallLogEntryEventResponseReceived,
    CallLogEntryEventProcessingFailed,
    CallLogEntryHangupRequested,
    CallLogEntryIncomingCallAnswered,
    CallLogEntryCallAddedToBridge,
    CallLogEntryBatchCalloutApiRequest,
    CallLogEntryBatchCalloutApiResponse,
    CallLogEntryBatchCalloutSessionInitiated,
    CallLogEntryPatchApiRequest,
    CallLogEntryMenuStarted,
    CallLogEntryDtmfReceived,
    CallLogEntryMenuInputMatched,
    CallLogEntryMenuInputFailed,
    CallLogEntryMenuTimeout,
    CallLogEntryDuplicateMessagesName,
    CallLogEntryDuplicateRecordingName,
    CallLogEntryDuplicateCallName,
    CallLogEntryMessageAlreadyStopped,
    CallLogEntryAmdFailed,
    CallLogEntryAmdNoBeep,
    CallLogEntryVoiceRelayCallConnected,
    CallLogEntryVoiceRelayCallDisconnected,
    CallLogEntryVoiceRelayCallFailed,
    CallLogEntryVoiceRelayTtsVoiceNotFound,
    CallLogEntryStreamCallConnected,
    CallLogEntryStreamCallDisconnected,
    CallLogEntryStreamCallFailed,
)

CALL_ID = "01ARZ3NDEKTSV4RRFFQ69G5FAA"

ENTRY_CASES = [
    (
        CallLogEntryCalloutApiRequest,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "CALLOUT_API_REQUEST",
            "message": "Callout API request",
            "payload": {
                "body": '{"to":{"type":"PHONE","phone":{"number":"+15551234567"}}}'
            },
        },
    ),
    (
        CallLogEntryCalloutApiResponse,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "CALLOUT_API_RESPONSE",
            "message": "Callout API response",
            "payload": {
                "body": '{"callId":"01AN4Z07BY79KA1307SR9X4MVD"}',
                "responseCode": 200,
                "responseTimeMs": 42,
            },
        },
    ),
    (
        CallLogEntryAmdCommandExecuted,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "AMD_COMMAND_EXECUTED",
            "message": "Command executed: AMD",
            "payload": {},
        },
    ),
    (
        CallLogEntryAmdResult,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "AMD_RESULT",
            "message": "AMD result",
            "payload": {"result": "HUMAN", "durationMs": 2500},
        },
    ),
    (
        CallLogEntryAmdBeep,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "AMD_BEEP",
            "message": "AMD beep",
            "payload": {"durationMs": 350},
        },
    ),
    (
        CallLogEntryCallIncoming,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "CALL_INCOMING",
            "message": "Incoming call",
            "payload": {
                "callType": "PHONE",
                "from": "+15551234567",
                "to": "+15557654321",
            },
        },
    ),
    (
        CallLogEntryCallInitiated,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "CALL_INITIATED",
            "message": "Call initiated",
            "payload": {
                "callType": "PHONE",
                "from": "+15551234567",
                "to": "+15557654321",
                "callName": "outgoing",
            },
        },
    ),
    (
        CallLogEntryDialing,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "DIALING",
            "message": "Dialing",
            "payload": {
                "dialTimeoutDurationSeconds": 45,
                "maxCallDurationSeconds": 3600,
            },
        },
    ),
    (
        CallLogEntryCallAnswered,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "CALL_ANSWERED",
            "message": "Call answered",
            "payload": {},
        },
    ),
    (
        CallLogEntryCallEnded,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "CALL_ENDED",
            "message": "Call ended",
            "payload": {"result": "COMPLETED", "reason": "CALLEE_HANGUP"},
        },
    ),
    (
        CallLogEntryCallFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "CALL_FAILED",
            "message": "Call failed",
            "payload": {
                "reason": "NO_MORE_ROUTES",
                "message": "No route to destination",
            },
        },
    ),
    (
        CallLogEntryCallFlowPaused,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "CALL_FLOW_PAUSED",
            "message": "Call flow paused",
            "payload": {"durationMs": 3000},
        },
    ),
    (
        CallLogEntryRecordingStarted,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "RECORDING_STARTED",
            "message": "Recording started",
            "payload": {
                "recordingName": "main-recording",
                "format": "MP3",
                "recordingType": "COMBINED",
                "destinationUrl": "s3://my-bucket/recordings",
                "transcriptionEnabled": True,
                "transcriptionLocale": "en-US",
            },
        },
    ),
    (
        CallLogEntryRecordingFinished,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "RECORDING_FINISHED",
            "message": "Recording finished",
            "payload": {
                "recordingName": "main-recording",
                "destinationUrl": "s3://my-bucket/recordings",
            },
        },
    ),
    (
        CallLogEntryRecordingFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "RECORDING_FAILED",
            "message": "Recording failed",
            "payload": {
                "recordingName": "main-recording",
                "destinationUrl": "s3://my-bucket/recordings",
            },
        },
    ),
    (
        CallLogEntryRecordingStopped,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "RECORDING_STOPPED",
            "message": "Recording stopped",
            "payload": {"recordingName": "main-recording"},
        },
    ),
    (
        CallLogEntryRecordingNotFound,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "WARNING",
            "code": "RECORDING_NOT_FOUND",
            "message": "Recording not found",
            "payload": {"recordingName": "main-recording"},
        },
    ),
    (
        CallLogEntryRecordingDelivered,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "RECORDING_DELIVERED",
            "message": "Recording delivered",
            "payload": {
                "recordingName": "main-recording",
                "destinationUrl": "s3://my-bucket/recordings",
            },
        },
    ),
    (
        CallLogEntryRecordingDeliveryFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "RECORDING_DELIVERY_FAILED",
            "message": "Recording delivery failed",
            "payload": {
                "recordingName": "main-recording",
                "destinationUrl": "s3://my-bucket/recordings",
                "message": "Access denied to destination bucket",
            },
        },
    ),
    (
        CallLogEntryRecordingProcessingRetry,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "RECORDING_PROCESSING_RETRY",
            "message": "Recording processing retry",
            "payload": {
                "recordingName": "main-recording",
                "destinationUrl": "s3://my-bucket/recordings",
            },
        },
    ),
    (
        CallLogEntryTranscriptionDelivered,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "TRANSCRIPTION_DELIVERED",
            "message": "Transcription delivered",
            "payload": {},
        },
    ),
    (
        CallLogEntryTranscriptionDeliveryFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "TRANSCRIPTION_DELIVERY_FAILED",
            "message": "Transcription delivery failed",
            "payload": {"message": "Destination returned 503"},
        },
    ),
    (
        CallLogEntryTranscriptionProcessingRetry,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "TRANSCRIPTION_PROCESSING_RETRY",
            "message": "Transcription processing retry",
            "payload": {},
        },
    ),
    (
        CallLogEntryRecordingDeliveryNotification,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "RECORDING_DELIVERY_NOTIFICATION",
            "message": "Recording delivery notification",
            "payload": {
                "message": "Recording available at s3://my-bucket/recordings/main-recording.mp3"
            },
        },
    ),
    (
        CallLogEntryTtsPlayback,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "TTS_PLAYBACK",
            "message": "TTS playback started",
            "payload": {
                "messageName": "greeting",
                "text": "Hello world",
                "voiceName": "en-US-Emma",
            },
        },
    ),
    (
        CallLogEntryTtsPlaybackFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "TTS_PLAYBACK_FAILED",
            "message": "TTS playback failed",
            "payload": {
                "messageName": "greeting",
                "message": "Voice not available",
            },
        },
    ),
    (
        CallLogEntryExternalMediaPlayback,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "EXTERNAL_MEDIA_PLAYBACK",
            "message": "External media playback started",
            "payload": {
                "messageName": "greeting",
                "url": "https://example.com/media/greeting.mp3",
            },
        },
    ),
    (
        CallLogEntryExternalMediaPlaybackFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "EXTERNAL_MEDIA_PLAYBACK_FAILED",
            "message": "External media playback failed",
            "payload": {
                "messageName": "greeting",
                "message": "Media file could not be decoded",
            },
        },
    ),
    (
        CallLogEntryExternalMediaDownloaded,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "EXTERNAL_MEDIA_DOWNLOADED",
            "message": "External media downloaded",
            "payload": {
                "messageName": "greeting",
                "url": "https://example.com/media/greeting.mp3",
            },
        },
    ),
    (
        CallLogEntryExternalMediaCacheHit,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "EXTERNAL_MEDIA_CACHE_HIT",
            "message": "External media cache hit",
            "payload": {
                "messageName": "greeting",
                "url": "https://example.com/media/greeting.mp3",
            },
        },
    ),
    (
        CallLogEntryPlaybackStopped,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "PLAYBACK_STOPPED",
            "message": "Playback stopped",
            "payload": {"messageNames": "greeting,menu-prompt", "flags": ""},
        },
    ),
    (
        CallLogEntryEventRequestSent,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "WEBHOOK_REQUEST_SENT",
            "message": "Webhook request sent",
            "payload": {
                "webhookName": "onAnswer",
                "url": "https://example.com/webhooks/voice",
                "body": '{"event":"ANSWERED"}',
            },
        },
    ),
    (
        CallLogEntryEventResponseReceived,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "WEBHOOK_RESPONSE_RECEIVED",
            "message": "Webhook response received",
            "payload": {
                "webhookName": "onAnswer",
                "body": '{"svaml":[{"command":"hangup"}]}',
                "responseTimeMs": 120,
                "responseCode": 200,
            },
        },
    ),
    (
        CallLogEntryEventProcessingFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "WEBHOOK_PROCESSING_FAILED",
            "message": "Webhook processing failed",
            "payload": {
                "webhookName": "onAnswer",
                "message": "Response was not valid SVAML",
            },
        },
    ),
    (
        CallLogEntryHangupRequested,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "HANGUP_REQUESTED",
            "message": "Hangup requested",
            "payload": {"callName": "outgoing"},
        },
    ),
    (
        CallLogEntryIncomingCallAnswered,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "INCOMING_CALL_ANSWERED",
            "message": "Incoming call answered",
            "payload": {},
        },
    ),
    (
        CallLogEntryCallAddedToBridge,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "CALL_ADDED_TO_BRIDGE",
            "message": "Call added to bridge",
            "payload": {"bridgeName": "support-bridge"},
        },
    ),
    (
        CallLogEntryBatchCalloutApiRequest,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "BATCH_CALLOUT_API_REQUEST",
            "message": "Batch callout API request",
            "payload": {
                "ttlSeconds": 90,
                "requestedCps": 5,
                "body": '{"svaml":[{"command":"hangup"}]}',
            },
        },
    ),
    (
        CallLogEntryBatchCalloutApiResponse,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "BATCH_CALLOUT_API_RESPONSE",
            "message": "Batch callout API response",
            "payload": {
                "body": '{"batchId":"01AN4Z07BY79KA1307SR9X4MVD"}',
                "responseTimeMs": 42,
                "responseCode": 200,
            },
        },
    ),
    (
        CallLogEntryBatchCalloutSessionInitiated,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "BATCH_CALLOUT_SESSION_INITIATED",
            "message": "Batch callout session initiated",
            "payload": {"compiledBody": '{"svaml":[{"command":"hangup"}]}'},
        },
    ),
    (
        CallLogEntryPatchApiRequest,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "PATCH_API_REQUEST",
            "message": "Patch API request",
            "payload": {
                "callName": "outgoing",
                "body": '{"svaml":[{"command":"hangup"}]}',
            },
        },
    ),
    (
        CallLogEntryMenuStarted,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "MENU_STARTED",
            "message": "Menu started",
            "payload": {
                "minimumInputLength": 1,
                "maximumInputLength": 4,
                "terminatingSequence": "#",
                "inputTimeoutDurationSeconds": 5,
                "repeatCount": 2,
            },
        },
    ),
    (
        CallLogEntryDtmfReceived,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "DTMF_RECEIVED",
            "message": "DTMF received",
            "payload": {"inputSequence": "12"},
        },
    ),
    (
        CallLogEntryMenuInputMatched,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "MENU_INPUT_MATCHED",
            "message": "Menu input matched",
            "payload": {"inputSequence": "12"},
        },
    ),
    (
        CallLogEntryMenuInputFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "MENU_INPUT_FAILED",
            "message": "Menu input failed",
            "payload": {"inputSequence": "12"},
        },
    ),
    (
        CallLogEntryMenuTimeout,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "MENU_TIMEOUT",
            "message": "Menu timeout",
            "payload": {},
        },
    ),
    (
        CallLogEntryDuplicateMessagesName,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "WARNING",
            "code": "DUPLICATE_MESSAGES_NAME",
            "message": "Duplicate messagesName, command dropped",
            "payload": {"value": "greeting"},
        },
    ),
    (
        CallLogEntryDuplicateRecordingName,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "WARNING",
            "code": "DUPLICATE_RECORDING_NAME",
            "message": "Duplicate recordingName, executing onFailure commands",
            "payload": {"value": "greeting"},
        },
    ),
    (
        CallLogEntryDuplicateCallName,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "WARNING",
            "code": "DUPLICATE_CALL_NAME",
            "message": "Duplicate callName, executing onFailure commands",
            "payload": {"value": "greeting"},
        },
    ),
    (
        CallLogEntryMessageAlreadyStopped,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "WARNING",
            "code": "MESSAGE_ALREADY_STOPPED",
            "message": "Message already stopped",
            "payload": {"messageName": "greeting"},
        },
    ),
    (
        CallLogEntryAmdNoBeep,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "AMD_NO_BEEP",
            "message": "AMD no beep",
            "payload": {"durationMs": 5000},
        },
    ),
    (
        CallLogEntryAmdFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "AMD_FAILED",
            "message": "AMD failed",
            "payload": {"durationMs": 4200},
        },
    ),
    (
        CallLogEntryVoiceRelayCallConnected,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "VOICE_RELAY_CALL_CONNECTED",
            "message": "Voice relay call connected",
            "payload": {
                "endpoint": "wss://acme.com/agent",
                "ttsVoice": "Emma",
                "sttLanguage": "en-US",
                "enableInterruptions": True,
            },
        },
    ),
    (
        CallLogEntryVoiceRelayCallDisconnected,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "VOICE_RELAY_CALL_DISCONNECTED",
            "message": "Voice relay call disconnected",
            "payload": {"endpoint": "wss://acme.com/agent"},
        },
    ),
    (
        CallLogEntryVoiceRelayCallFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "VOICE_RELAY_CALL_FAILED",
            "message": "Voice relay call failed",
            "payload": {
                "endpoint": "wss://acme.com/agent",
                "message": "WebSocket connection refused",
            },
        },
    ),
    (
        CallLogEntryVoiceRelayTtsVoiceNotFound,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "VOICE_RELAY_TTS_VOICE_NOT_FOUND",
            "message": "Voice relay hung up, TTS voice not found",
            "payload": {
                "endpoint": "wss://bot.example.com/relay",
                "ttsVoice": "Zolort",
            },
        },
    ),
    (
        CallLogEntryStreamCallConnected,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "STREAM_CALL_CONNECTED",
            "message": "Stream call connected",
            "payload": {
                "endpoint": "wss://example.com",
                "version": 1,
                "codec": "PCM",
                "sampleRate": 16000,
            },
        },
    ),
    (
        CallLogEntryStreamCallDisconnected,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "INFO",
            "code": "STREAM_CALL_DISCONNECTED",
            "message": "Stream call disconnected",
            "payload": {"endpoint": "wss://example.com"},
        },
    ),
    (
        CallLogEntryStreamCallFailed,
        {
            "callId": "01ARZ3NDEKTSV4RRFFQ69G5FAA",
            "serviceId": "6e124178-c29d-46a5-943c-5c2ae544aade",
            "sessionId": "01BX5ZZKBKACTAV9WEVGEMMVRB",
            "eventTime": "2026-01-01T12:00:00.123Z",
            "logLevel": "ERROR",
            "code": "STREAM_CALL_FAILED",
            "message": "Stream call failed",
            "payload": {
                "endpoint": "wss://example.com",
                "message": "WebSocket connection refused",
            },
        },
    ),
]


def _entry(code):
    return next(entry for _, entry in ENTRY_CASES if entry["code"] == code)


def _parse(payload):
    return parses_response(ListCallLogsResponse.model_validate)(payload)


@pytest.mark.parametrize(
    "entry_class, entry",
    ENTRY_CASES,
    ids=[entry["code"] for _, entry in ENTRY_CASES],
)
def test_list_call_logs_response_expects_entry_resolved_by_code(
    entry_class, entry
):
    """Test that every documented code resolves to its own entry model."""
    response = _parse({"logs": [entry]})

    assert type(response.logs[0]) is entry_class
    assert response.logs[0].code == entry["code"]


@pytest.mark.parametrize(
    "entry_class, entry",
    ENTRY_CASES,
    ids=[entry["code"] for _, entry in ENTRY_CASES],
)
def test_list_call_logs_response_expects_payload_parsed_by_alias(
    entry_class, entry
):
    """Test that every payload is parsed from, and dumped back to, its wire names."""
    payload = _parse({"logs": [entry]}).logs[0].payload

    dumped = (
        payload
        if isinstance(payload, dict)
        else payload.model_dump(by_alias=True, exclude_none=True)
    )
    assert dumped == entry["payload"]


def test_list_call_logs_response_expects_envelope_fields_parsed():
    """Test that the envelope fields are mapped from their camelCase wire names."""
    entry = _parse({"logs": [ENTRY_CASES[0][1]]}).logs[0]

    assert entry.call_id == CALL_ID
    assert entry.service_id == "6e124178-c29d-46a5-943c-5c2ae544aade"
    assert entry.session_id == "01BX5ZZKBKACTAV9WEVGEMMVRB"
    assert entry.event_time.year == 2026
    assert entry.log_level == "INFO"
    assert entry.message == "Callout API request"


def test_list_call_logs_response_expects_optional_envelope_fields_default_to_none():
    """Test that serviceId and sessionId are optional."""
    entry = {
        key: value
        for key, value in ENTRY_CASES[0][1].items()
        if key not in ("serviceId", "sessionId")
    }

    parsed = _parse({"logs": [entry]}).logs[0]

    assert parsed.service_id is None
    assert parsed.session_id is None


def test_list_call_logs_response_expects_from_keyword_mapped_to_from_underscore():
    """Test that the reserved keyword `from` is exposed as `from_`."""
    payload = _parse({"logs": [_entry("CALL_INITIATED")]}).logs[0].payload

    assert payload.from_ == "+15551234567"
    assert payload.to == "+15557654321"


def test_list_call_logs_response_expects_event_name_mapped_from_webhook_name():
    """Test that the wire name `webhookName` is exposed as `event_name`."""
    payload = (
        _parse({"logs": [_entry("WEBHOOK_REQUEST_SENT")]}).logs[0].payload
    )

    assert (
        payload.event_name
        == _entry("WEBHOOK_REQUEST_SENT")["payload"]["webhookName"]
    )


def test_list_call_logs_response_expects_empty_payload_for_codes_without_details():
    """Test that a code with no details exposes an empty payload."""
    payload = _parse({"logs": [_entry("CALL_ANSWERED")]}).logs[0].payload

    assert payload == {}


def test_list_call_logs_response_expects_entries_keep_their_order():
    """Test that the entries keep the order sent by the API."""
    response = _parse({"logs": [entry for _, entry in ENTRY_CASES[:3]]})

    assert [e.code for e in response.logs] == [
        "CALLOUT_API_REQUEST",
        "CALLOUT_API_RESPONSE",
        "AMD_COMMAND_EXECUTED",
    ]


def test_list_call_logs_response_expects_empty_logs_list():
    """Test that a call with no recorded logs returns an empty list."""
    assert _parse({"logs": []}).logs == []


def test_list_call_logs_response_expects_raw_response_for_unknown_code():
    """Test that a code unknown to the SDK is returned as SinchRawResponse."""
    unknown = {
        **ENTRY_CASES[0][1],
        "code": "A_FUTURE_CODE",
        "payload": {"x": 1},
    }

    response = _parse({"logs": [unknown, ENTRY_CASES[0][1]]})

    assert isinstance(response.logs[0], SinchRawResponse)
    assert response.logs[0].model_dump()["code"] == "A_FUTURE_CODE"
    assert isinstance(response.logs[1], CallLogEntryCalloutApiRequest)


def test_list_call_logs_response_expects_raw_response_for_known_code_with_invalid_payload():
    """Test that a known code whose payload does not fit its model becomes a SinchRawResponse."""
    invalid = {**ENTRY_CASES[1][1], "payload": {"body": "only the body"}}

    response = _parse({"logs": [invalid]})

    assert isinstance(response.logs[0], SinchRawResponse)


def test_list_call_logs_response_expects_validation_error_for_missing_logs():
    """Test that logs is required."""
    with pytest.raises(Exception):
        ListCallLogsResponse.model_validate({})
