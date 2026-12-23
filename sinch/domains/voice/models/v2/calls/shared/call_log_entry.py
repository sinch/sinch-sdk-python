from typing import Annotated, Union

from sinch.core.models.internal.unions import ResolveUnion
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_amd_beep import (
    CallLogEntryAmdBeep,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_amd_command_executed import (
    CallLogEntryAmdCommandExecuted,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_amd_failed import (
    CallLogEntryAmdFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_amd_no_beep import (
    CallLogEntryAmdNoBeep,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_amd_result import (
    CallLogEntryAmdResult,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_batch_callout_api_request import (
    CallLogEntryBatchCalloutApiRequest,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_batch_callout_api_response import (
    CallLogEntryBatchCalloutApiResponse,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_batch_callout_session_initiated import (
    CallLogEntryBatchCalloutSessionInitiated,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_call_added_to_bridge import (
    CallLogEntryCallAddedToBridge,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_call_answered import (
    CallLogEntryCallAnswered,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_call_ended import (
    CallLogEntryCallEnded,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_call_failed import (
    CallLogEntryCallFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_call_flow_paused import (
    CallLogEntryCallFlowPaused,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_call_incoming import (
    CallLogEntryCallIncoming,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_call_initiated import (
    CallLogEntryCallInitiated,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_callout_api_request import (
    CallLogEntryCalloutApiRequest,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_callout_api_response import (
    CallLogEntryCalloutApiResponse,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_dialing import (
    CallLogEntryDialing,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_dtmf_received import (
    CallLogEntryDtmfReceived,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_duplicate_call_name import (
    CallLogEntryDuplicateCallName,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_duplicate_messages_name import (
    CallLogEntryDuplicateMessagesName,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_duplicate_recording_name import (
    CallLogEntryDuplicateRecordingName,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_event_processing_failed import (
    CallLogEntryEventProcessingFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_event_request_sent import (
    CallLogEntryEventRequestSent,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_event_response_received import (
    CallLogEntryEventResponseReceived,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_external_media_cache_hit import (
    CallLogEntryExternalMediaCacheHit,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_external_media_downloaded import (
    CallLogEntryExternalMediaDownloaded,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_external_media_playback import (
    CallLogEntryExternalMediaPlayback,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_external_media_playback_failed import (
    CallLogEntryExternalMediaPlaybackFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_hangup_requested import (
    CallLogEntryHangupRequested,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_incoming_call_answered import (
    CallLogEntryIncomingCallAnswered,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_menu_input_failed import (
    CallLogEntryMenuInputFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_menu_input_matched import (
    CallLogEntryMenuInputMatched,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_menu_started import (
    CallLogEntryMenuStarted,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_menu_timeout import (
    CallLogEntryMenuTimeout,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_message_already_stopped import (
    CallLogEntryMessageAlreadyStopped,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_patch_api_request import (
    CallLogEntryPatchApiRequest,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_playback_stopped import (
    CallLogEntryPlaybackStopped,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_recording_delivered import (
    CallLogEntryRecordingDelivered,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_recording_delivery_failed import (
    CallLogEntryRecordingDeliveryFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_recording_delivery_notification import (
    CallLogEntryRecordingDeliveryNotification,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_recording_failed import (
    CallLogEntryRecordingFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_recording_finished import (
    CallLogEntryRecordingFinished,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_recording_not_found import (
    CallLogEntryRecordingNotFound,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_recording_processing_retry import (
    CallLogEntryRecordingProcessingRetry,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_recording_started import (
    CallLogEntryRecordingStarted,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_recording_stopped import (
    CallLogEntryRecordingStopped,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_stream_call_connected import (
    CallLogEntryStreamCallConnected,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_stream_call_disconnected import (
    CallLogEntryStreamCallDisconnected,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_stream_call_failed import (
    CallLogEntryStreamCallFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_transcription_delivered import (
    CallLogEntryTranscriptionDelivered,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_transcription_delivery_failed import (
    CallLogEntryTranscriptionDeliveryFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_transcription_processing_retry import (
    CallLogEntryTranscriptionProcessingRetry,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_tts_playback import (
    CallLogEntryTtsPlayback,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_tts_playback_failed import (
    CallLogEntryTtsPlaybackFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_voice_relay_call_connected import (
    CallLogEntryVoiceRelayCallConnected,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_voice_relay_call_disconnected import (
    CallLogEntryVoiceRelayCallDisconnected,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_voice_relay_call_failed import (
    CallLogEntryVoiceRelayCallFailed,
)
from sinch.domains.voice.models.v2.calls.shared.call_log_entry_voice_relay_tts_voice_not_found import (
    CallLogEntryVoiceRelayTtsVoiceNotFound,
)

CallLogEntry = Annotated[
    Union[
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
        CallLogEntryRecordingStopped,
        CallLogEntryRecordingNotFound,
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
        CallLogEntryAmdNoBeep,
        CallLogEntryAmdFailed,
        CallLogEntryVoiceRelayCallConnected,
        CallLogEntryVoiceRelayCallDisconnected,
        CallLogEntryVoiceRelayCallFailed,
        CallLogEntryVoiceRelayTtsVoiceNotFound,
        CallLogEntryStreamCallConnected,
        CallLogEntryStreamCallDisconnected,
        CallLogEntryStreamCallFailed,
    ],
    ResolveUnion(discriminator="code"),
]
