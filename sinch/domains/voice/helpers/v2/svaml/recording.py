import warnings
from collections.abc import Sequence
from typing import Optional, Union, cast, overload

from sinch.core.models.internal.utils import strip_unset
from sinch.core.sentinel import UNSET, UnsetOr
from sinch.domains.voice.helpers.v2.svaml.internal.utils import as_commands
from sinch.domains.voice.models.v2.svaml.types import (
    RecordingDestinationDict,
    RecordingDestinationType,
    RecordingFormatType,
    RecordingOptionsDict,
    RecordingType,
    StartRecordingCommandDict,
    StopRecordingCommandDict,
    SvamlCommandDict,
    TranscriptionOptionsDict,
)


class Recording:
    """Helpers to build the call recording SVAML commands."""

    @overload
    @staticmethod
    def options(
        destination: RecordingDestinationDict,
        *,
        format: UnsetOr[RecordingFormatType] = UNSET,
        recording_type: UnsetOr[RecordingType] = UNSET,
        transcription_options: UnsetOr[TranscriptionOptionsDict] = UNSET,
    ) -> RecordingOptionsDict: ...

    @overload
    @staticmethod
    def options(
        destination: RecordingDestinationType,
        url: str,
        credentials: str,
        *,
        format: UnsetOr[RecordingFormatType] = UNSET,
        recording_type: UnsetOr[RecordingType] = UNSET,
        transcription_options: UnsetOr[TranscriptionOptionsDict] = UNSET,
    ) -> RecordingOptionsDict: ...

    @staticmethod
    def options(
        destination: Union[RecordingDestinationDict, RecordingDestinationType],
        url: Optional[str] = None,
        credentials: Optional[str] = None,
        *,
        format: UnsetOr[RecordingFormatType] = UNSET,
        recording_type: UnsetOr[RecordingType] = UNSET,
        transcription_options: UnsetOr[TranscriptionOptionsDict] = UNSET,
    ) -> RecordingOptionsDict:
        """
        Recording options to deliver the recording to a storage.

        :param destination: The storage the recording is delivered to. Set
            exactly one of the following keys, which selects the storage
            service:

            - ``aws``: Amazon S3 bucket. Needs ``url`` (``s3://{bucketName}/{path}``),
              ``credentials`` (an access key pair) and ``region``.
            - ``gcp``: Google Cloud Storage bucket. Needs ``url``
              (``gs://{bucketName}/{path}``) and ``credentials`` (an access
              key pair).
            - ``azure``: Azure Blob Storage container. Needs ``url``
              (``azure://{storageAccountName}/{containerName}/{path}``) and
              ``credentials`` (an account key).
            - ``https``: Pre-signed URL the file is uploaded to with an HTTP
              ``PUT`` request. Needs only ``url``, since no credentials are
              used.

            The deprecated form ``options(destination, url, credentials)``
            is still accepted: ``destination`` is then ``AWS``, ``GCP`` or
            ``AZURE``. It is sent as is, the Voice API no longer accepts it,
            and it emits a ``DeprecationWarning``.
        :type destination: Union[RecordingDestinationDict, RecordingDestinationType]
        :param url: Destination URL of the recording. Only for the deprecated
            string form of ``destination``.

            .. deprecated:: 2.6.0
                Set the ``url`` inside the ``destination`` object. This
                parameter will be removed in 3.0.
        :type url: Optional[str]
        :param credentials: Credentials to the storage. Only for the
            deprecated string form of ``destination``.

            .. deprecated:: 2.6.0
                Set the ``credentials`` inside the ``destination`` object.
                This parameter will be removed in 3.0.
        :type credentials: Optional[str]
        :param format: Audio format for this recording. Defaults to ``MP3``.

            - ``MP3``: MPEG Audio Layer III compressed audio format.
            - ``WAV``: Waveform Audio File Format, uncompressed audio.
        :type format: UnsetOr[RecordingFormatType]
        :param recording_type: The type of recording to perform. Defaults to
            ``COMBINED``.

            - ``COMBINED``: Record inbound and outbound voice streams.
            - ``INBOUND``: Record inbound voice stream only.
            - ``OUTBOUND``: Record outbound voice stream only.
        :type recording_type: UnsetOr[RecordingType]
        :param transcription_options: Configuration for automatic
            speech-to-text transcription of the recording: ``is_enabled``
            (if true, the recording will be transcribed to text),
            ``locale`` (language code in BCP-47 format, defaults to
            ``en-US``) and ``destination`` (the storage the transcript is
            delivered to, with the same keys as ``destination`` above). When
            ``destination`` is omitted, the transcript is stored next to the
            recording, unless the recording uses an ``https`` destination:
            a pre-signed URL points to a single file, so set ``destination``
            to receive the transcript in that case.
        :type transcription_options: UnsetOr[TranscriptionOptionsDict]
        :returns: The recording options.
        :rtype: RecordingOptionsDict
        :raises TypeError: If ``url`` or ``credentials`` are mixed with a
            destination object, or missing with the string form.
        """
        if isinstance(destination, str):
            if url is None or credentials is None:
                raise TypeError(
                    "url and credentials are required when destination is a "
                    "string."
                )
            warnings.warn(
                "Recording.options(destination, url, credentials) with a "
                "string destination is deprecated since 2.6.0; pass a "
                "destination object instead. "
                "It will be removed in 3.0.",
                DeprecationWarning,
                stacklevel=2,
            )
        elif url is not None or credentials is not None:
            raise TypeError(
                "url and credentials can only be used when destination is a "
                "string."
            )
        return cast(
            RecordingOptionsDict,
            strip_unset(
                {
                    "destination": destination,
                    "destination_url": url if url is not None else UNSET,
                    "credentials": (
                        credentials if credentials is not None else UNSET
                    ),
                    "format": format,
                    "recording_type": recording_type,
                    "transcription_options": transcription_options,
                }
            ),
        )

    @staticmethod
    def start(
        options: RecordingOptionsDict,
        *,
        name: UnsetOr[str] = UNSET,
        on_finish: UnsetOr[
            Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        ] = UNSET,
        on_failure: UnsetOr[
            Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        ] = UNSET,
    ) -> StartRecordingCommandDict:
        r"""
        Starts recording the call. This is a non-blocking command — execution
        continues to the next command in the sequence immediately after
        recording begins.

        :param options: Recording options for this recording, built with
            :meth:`options`.
        :type options: RecordingOptionsDict
        :param name: Identifier for this recording within the session,
            between 1 and 32 characters, matching ``^\S+$``. Must be unique
            across active recordings in the session. Setting the recording
            name is useful for stopping the recording with :meth:`stop`. If
            name is not set, recording can only be stopped when the call is
            disconnected.
        :type name: UnsetOr[str]
        :param on_finish: Commands to execute when the recording is
            successfully stopped. Note that this does not mean that the file
            is delivered to the configured destination yet.
        :type on_finish: UnsetOr[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        :param on_failure: Commands to execute if the recording fails to
            start. If omitted, failures are silently ignored and the call
            flow continues.
        :type on_failure: UnsetOr[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        :returns: The ``startRecording`` command.
        :rtype: StartRecordingCommandDict
        """
        events = strip_unset(
            {
                "on_finish": as_commands(on_finish),
                "on_failure": as_commands(on_failure),
            }
        )
        return cast(
            StartRecordingCommandDict,
            strip_unset(
                {
                    "command": "startRecording",
                    "recording_name": name,
                    "recording_options": options,
                    "events": events if events else UNSET,
                }
            ),
        )

    @staticmethod
    def stop(name: str) -> StopRecordingCommandDict:
        r"""
        Stops a recording previously started by :meth:`start`. This is a
        non-blocking command — execution continues to the next command in
        the sequence immediately after the stop is initiated.

        :param name: Name of the recording to stop, as set by ``name`` in
            :meth:`start`. Between 1 and 32 characters, matching ``^\S+$``.
        :type name: str
        :returns: The ``stopRecording`` command.
        :rtype: StopRecordingCommandDict
        """
        return {"command": "stopRecording", "recording_name": name}
