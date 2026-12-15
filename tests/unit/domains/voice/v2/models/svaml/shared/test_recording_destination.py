import pytest
from pydantic import TypeAdapter, ValidationError

from sinch.domains.voice.models.v2.svaml.shared.recording_destination import (
    RecordingAwsDestination,
    RecordingAzureDestination,
    RecordingDestination,
    RecordingDestinationAws,
    RecordingDestinationAzure,
    RecordingDestinationGcp,
    RecordingDestinationHttps,
    RecordingGcpDestination,
    RecordingHttpsDestination,
)

recording_destination_adapter = TypeAdapter(RecordingDestination)


def test_recording_destination_expects_aws_variant_resolved():
    """Test that an `aws` payload resolves to the AWS variant."""
    model = recording_destination_adapter.validate_python(
        {
            "aws": {
                "url": "s3://voice-recordings-prod/calls",
                "credentials": {
                    "type": "ACCESS_KEY_PAIR",
                    "access_key_pair": {
                        "access_key": "AKIAIOSFODNN7EXAMPLE",
                        "secret_key": "secret",
                    },
                },
                "region": "eu-central-1",
            }
        }
    )

    assert isinstance(model, RecordingDestinationAws)
    assert isinstance(model.aws, RecordingAwsDestination)
    assert model.aws.region == "eu-central-1"
    assert model.aws.credentials.access_key_pair.access_key == (
        "AKIAIOSFODNN7EXAMPLE"
    )


def test_recording_destination_expects_gcp_variant_resolved():
    """Test that a `gcp` payload resolves to the GCP variant."""
    model = recording_destination_adapter.validate_python(
        {
            "gcp": {
                "url": "gs://voice-recordings-prod/calls",
                "credentials": {
                    "type": "ACCESS_KEY_PAIR",
                    "accessKeyPair": {"accessKey": "GOOG1", "secretKey": "s"},
                },
            }
        }
    )

    assert isinstance(model, RecordingDestinationGcp)
    assert isinstance(model.gcp, RecordingGcpDestination)
    assert model.gcp.credentials.access_key_pair.secret_key == "s"


def test_recording_destination_expects_azure_variant_resolved():
    """Test that an `azure` payload resolves to the Azure variant."""
    model = recording_destination_adapter.validate_python(
        {
            "azure": {
                "url": "azure://account/recordings/calls",
                "credentials": {
                    "type": "ACCOUNT_KEY",
                    "accountKey": {"secretKey": "key=="},
                },
            }
        }
    )

    assert isinstance(model, RecordingDestinationAzure)
    assert isinstance(model.azure, RecordingAzureDestination)
    assert model.azure.credentials.account_key.secret_key == "key=="


def test_recording_destination_expects_https_variant_resolved():
    """Test that an `https` payload resolves to the HTTPS variant."""
    model = recording_destination_adapter.validate_python(
        {"https": {"url": "https://example.com/recording.mp3?sig=abc"}}
    )

    assert isinstance(model, RecordingDestinationHttps)
    assert isinstance(model.https, RecordingHttpsDestination)
    assert model.https.url == "https://example.com/recording.mp3?sig=abc"


def test_recording_destination_expects_dump_by_alias():
    """Test that the destination is dumped with the wire (camelCase) names."""
    model = recording_destination_adapter.validate_python(
        {
            "aws": {
                "url": "s3://voice-recordings-prod/calls",
                "credentials": {
                    "type": "ACCESS_KEY_PAIR",
                    "access_key_pair": {
                        "access_key": "AKIAIOSFODNN7EXAMPLE",
                        "secret_key": "secret",
                    },
                },
                "region": "eu-central-1",
            }
        }
    )

    assert model.model_dump(by_alias=True, exclude_none=True) == {
        "aws": {
            "url": "s3://voice-recordings-prod/calls",
            "credentials": {
                "type": "ACCESS_KEY_PAIR",
                "accessKeyPair": {
                    "accessKey": "AKIAIOSFODNN7EXAMPLE",
                    "secretKey": "secret",
                },
            },
            "region": "eu-central-1",
        }
    }


def test_recording_destination_expects_validation_error_without_variant():
    """Test that a payload matching no variant is rejected."""
    with pytest.raises(ValidationError):
        recording_destination_adapter.validate_python({})


def test_recording_destination_expects_validation_error_for_incomplete_variant():
    """Test that a variant missing a required nested field is rejected."""
    with pytest.raises(ValidationError):
        recording_destination_adapter.validate_python(
            {"aws": {"url": "s3://voice-recordings-prod/calls"}}
        )
