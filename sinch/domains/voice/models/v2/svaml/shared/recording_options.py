from typing import Optional, Union

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)
from sinch.domains.voice.models.v2.svaml.shared.recording_destination import (
    RecordingDestination,
)
from sinch.domains.voice.models.v2.svaml.shared.transcription_options import (
    TranscriptionOptions,
)
from sinch.domains.voice.models.v2.svaml.types.recording_destination_type import (
    RecordingDestinationType,
)
from sinch.domains.voice.models.v2.svaml.types.recording_format_type import (
    RecordingFormatType,
)
from sinch.domains.voice.models.v2.svaml.types.recording_type import (
    RecordingType,
)


class RecordingOptions(BaseModelConfiguration):
    format: Optional[RecordingFormatType] = Field(default=None)
    recording_type: Optional[RecordingType] = Field(
        default=None, alias="recordingType"
    )
    destination: Optional[
        Union[RecordingDestination, RecordingDestinationType]
    ] = Field(
        default=None,
        description="The storage a recording or a transcript is delivered to. Exactly one property must be set, and its name selects the storage service. Exactly one of `destination` and the deprecated `destination_url` must be set. A request that sets both is rejected. With `destination`, the credentials are set inside the selected storage, for example `destination.aws.credentials`, and the deprecated top-level `credentials` must not be set.\n\n.. deprecated:: 2.6.0\n    Passing a string (`AWS`, `GCP` or `AZURE`) is deprecated and is no longer accepted by the API. Pass a destination object instead.",
    )
    destination_url: Optional[StrictStr] = Field(
        default=None,
        alias="destinationUrl",
        description="Destination URL for the recording.\n\n**Deprecated:** use `destination` instead. Cannot be combined with `destination`.\n\n.. deprecated:: 2.6.0\n    Use `destination` instead.",
    )
    credentials: Optional[StrictStr] = Field(
        default=None,
        description="**Deprecated:** use the `credentials` of the selected `destination` storage instead, for example `destination.aws.credentials`. This top-level `credentials` string can only be set together with `destination_url`, and must not be set together with `destination`.\n\nCredentials to third party storage. The format depends on the scheme of `destination_url`:\n\n- `s3` (Amazon S3): `accessKeyId:secretAccessKey:region`. `accessKeyId` and `secretAccessKey` are an AWS access key pair of an IAM user that is allowed to upload objects to the bucket. `region` is the AWS region code of the bucket, for example `eu-central-1`. Access keys are created in the AWS Management Console under **IAM** > **Users** > **Security credentials**.\n- `gs` (Google Cloud Storage): `accessKey:secret`. `accessKey` and `secret` are a Cloud Storage HMAC key of a service account that is allowed to create objects in the bucket. HMAC keys are created in the Google Cloud console under **Cloud Storage** > **Settings** > **Interoperability**.\n- `azure` (Azure Blob Storage): `accountKey`. `accountKey` is an access key of the storage account named in `destination_url`, which has the form `azure://{storageAccountName}/{containerName}/{path}`. Account keys are listed in the Azure portal under **Security + networking** > **Access keys** of the storage account. Shared access signature (SAS) tokens and connection strings are not supported as credentials.\n\n.. deprecated:: 2.6.0\n    Use the `credentials` of the selected `destination` instead.",
    )
    transcription_options: Optional[TranscriptionOptions] = Field(
        default=None, alias="transcriptionOptions"
    )
