from typing import Literal, TypedDict, Union

from typing_extensions import NotRequired


class RecordingAccessKeyPairDict(TypedDict):
    access_key: str
    secret_key: str


class RecordingAccountKeyDict(TypedDict):
    secret_key: str


class RecordingAwsCredentialsDict(TypedDict):
    type: Union[Literal["ACCESS_KEY_PAIR"], str]
    access_key_pair: RecordingAccessKeyPairDict


class RecordingGcpCredentialsDict(TypedDict):
    type: Union[Literal["ACCESS_KEY_PAIR"], str]
    access_key_pair: RecordingAccessKeyPairDict


class RecordingAzureCredentialsDict(TypedDict):
    type: Union[Literal["ACCOUNT_KEY"], str]
    account_key: RecordingAccountKeyDict


class RecordingAwsDestinationDict(TypedDict):
    url: str
    credentials: RecordingAwsCredentialsDict
    region: str


class RecordingGcpDestinationDict(TypedDict):
    url: str
    credentials: RecordingGcpCredentialsDict


class RecordingAzureDestinationDict(TypedDict):
    url: str
    credentials: RecordingAzureCredentialsDict


class RecordingHttpsDestinationDict(TypedDict):
    url: str


class RecordingDestinationDict(TypedDict):
    """Set exactly one of ``aws``, ``gcp``, ``azure`` or ``https``."""

    aws: NotRequired[RecordingAwsDestinationDict]
    gcp: NotRequired[RecordingGcpDestinationDict]
    azure: NotRequired[RecordingAzureDestinationDict]
    https: NotRequired[RecordingHttpsDestinationDict]
