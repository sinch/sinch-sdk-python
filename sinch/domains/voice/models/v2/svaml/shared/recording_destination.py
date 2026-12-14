from typing import Literal, Optional, Union

from pydantic import Field, StrictStr

from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class RecordingAccessKeyPair(BaseModelConfiguration):
    access_key: StrictStr = Field(
        default=...,
        alias="accessKey",
        description="Access key ID. Must be at least 1 character.",
    )
    secret_key: StrictStr = Field(
        default=...,
        alias="secretKey",
        description="Secret access key. Must be at least 1 character.",
    )


class RecordingAccountKey(BaseModelConfiguration):
    secret_key: StrictStr = Field(
        default=...,
        alias="secretKey",
        description="Storage account key. Must be at least 1 character.",
    )


class RecordingAwsCredentials(BaseModelConfiguration):
    type: Union[Literal["ACCESS_KEY_PAIR"], StrictStr] = Field(
        default=..., description="The type of the credentials."
    )
    access_key_pair: RecordingAccessKeyPair = Field(
        default=...,
        alias="accessKeyPair",
        description="AWS access key pair of an IAM user that is allowed to upload objects to the bucket. Access keys are created in the AWS Management Console under **IAM** > **Users** > **Security credentials**.",
    )


class RecordingGcpCredentials(BaseModelConfiguration):
    type: Union[Literal["ACCESS_KEY_PAIR"], StrictStr] = Field(
        default=..., description="The type of the credentials."
    )
    access_key_pair: RecordingAccessKeyPair = Field(
        default=...,
        alias="accessKeyPair",
        description="Cloud Storage HMAC key of a service account that is allowed to create objects in the bucket. HMAC keys are created in the Google Cloud console under **Cloud Storage** > **Settings** > **Interoperability**.",
    )


class RecordingAzureCredentials(BaseModelConfiguration):
    type: Union[Literal["ACCOUNT_KEY"], StrictStr] = Field(
        default=..., description="The type of the credentials."
    )
    account_key: RecordingAccountKey = Field(
        default=...,
        alias="accountKey",
        description="Access key of the storage account named in the destination `url`. Account keys are listed in the Azure portal under **Security + networking** > **Access keys** of the storage account. Shared access signature (SAS) tokens and connection strings are not supported.",
    )


class RecordingAwsDestination(BaseModelConfiguration):
    url: StrictStr = Field(
        default=...,
        description="Location of the file in the bucket, in the form `s3://{bucketName}/{path}`. Regex pattern: `^s3://`.",
    )
    credentials: RecordingAwsCredentials = Field(
        default=...,
        description="Credentials authorizing access to the Amazon S3 bucket. `type` selects which of the other properties is set.",
    )
    region: StrictStr = Field(
        default=...,
        description="AWS region code of the bucket. Must be at least 1 character.",
    )


class RecordingGcpDestination(BaseModelConfiguration):
    url: StrictStr = Field(
        default=...,
        description="Location of the file in the bucket, in the form `gs://{bucketName}/{path}`. Regex pattern: `^gs://`.",
    )
    credentials: RecordingGcpCredentials = Field(
        default=...,
        description="Credentials authorizing access to the Google Cloud Storage bucket. `type` selects which of the other properties is set.",
    )


class RecordingAzureDestination(BaseModelConfiguration):
    url: StrictStr = Field(
        default=...,
        description="Location of the file in the container, in the form `azure://{storageAccountName}/{containerName}/{path}`. Regex pattern: `^azure://`.",
    )
    credentials: RecordingAzureCredentials = Field(
        default=...,
        description="Credentials authorizing access to the Azure storage account. `type` selects which of the other properties is set.",
    )


class RecordingHttpsDestination(BaseModelConfiguration):
    url: StrictStr = Field(
        default=...,
        description="Pre-signed URL that accepts an HTTP `PUT` upload. It is used exactly as given, so no credentials are needed. Regex pattern: `^https://`.",
    )


class RecordingDestination(BaseModelConfiguration):
    """
    The storage a recording or a transcript is delivered to. Exactly one
    property must be set, and its name selects the storage service.
    """

    aws: Optional[RecordingAwsDestination] = Field(
        default=None, description="Amazon S3 bucket."
    )
    gcp: Optional[RecordingGcpDestination] = Field(
        default=None, description="Google Cloud Storage bucket."
    )
    azure: Optional[RecordingAzureDestination] = Field(
        default=None, description="Azure Blob Storage container."
    )
    https: Optional[RecordingHttpsDestination] = Field(
        default=None,
        description="Pre-signed URL the file is uploaded to with an HTTP `PUT` request.",
    )
