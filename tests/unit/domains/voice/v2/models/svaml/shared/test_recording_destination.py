from sinch.domains.voice.models.v2.svaml.shared.recording_destination import (
    RecordingAwsDestination,
    RecordingAzureDestination,
    RecordingDestination,
    RecordingGcpDestination,
    RecordingHttpsDestination,
)


def test_recording_destination_expects_parsed_aws_input():
    """Test that an AWS destination is parsed and dumped by alias."""
    model = RecordingDestination(
        aws={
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
    )

    assert isinstance(model.aws, RecordingAwsDestination)
    assert model.aws.region == "eu-central-1"
    assert model.aws.credentials.access_key_pair.access_key == (
        "AKIAIOSFODNN7EXAMPLE"
    )

    alias_dump = model.model_dump(by_alias=True, exclude_none=True)
    assert alias_dump == {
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


def test_recording_destination_expects_parsed_gcp_azure_https_input():
    """Test that the GCP, Azure and HTTPS destinations are parsed."""
    gcp = RecordingDestination(
        gcp={
            "url": "gs://voice-recordings-prod/calls",
            "credentials": {
                "type": "ACCESS_KEY_PAIR",
                "accessKeyPair": {"accessKey": "GOOG1", "secretKey": "s"},
            },
        }
    )
    azure = RecordingDestination(
        azure={
            "url": "azure://account/recordings/calls",
            "credentials": {
                "type": "ACCOUNT_KEY",
                "accountKey": {"secretKey": "key=="},
            },
        }
    )
    https = RecordingDestination(
        https={"url": "https://example.com/recording.mp3?sig=abc"}
    )

    assert isinstance(gcp.gcp, RecordingGcpDestination)
    assert gcp.gcp.credentials.access_key_pair.secret_key == "s"
    assert isinstance(azure.azure, RecordingAzureDestination)
    assert azure.azure.credentials.account_key.secret_key == "key=="
    assert isinstance(https.https, RecordingHttpsDestination)
    assert https.https.url == "https://example.com/recording.mp3?sig=abc"


def test_recording_destination_expects_all_optionals_default_to_none():
    """Test that all destination properties default to None."""
    model = RecordingDestination()

    assert model.aws is None
    assert model.gcp is None
    assert model.azure is None
    assert model.https is None
