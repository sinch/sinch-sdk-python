import os

from dotenv import load_dotenv

from sinch import SinchClient
from sinch.domains.voice.helpers.v2.svaml import (
    CommandsSequenceCreator,
    Recording,
)
from sinch.domains.voice.models.v2.svaml.types import RecordingDestinationDict


def build_storage_destination(
    url: str, credentials: str
) -> RecordingDestinationDict:
    """Build the recording destination, inferring the storage from the URL scheme."""
    if url.startswith("s3://"):
        access_key, secret_key, region = credentials.split(":")
        return {
            "aws": {
                "url": url,
                "region": region,
                "credentials": {
                    "type": "ACCESS_KEY_PAIR",
                    "access_key_pair": {
                        "access_key": access_key,
                        "secret_key": secret_key,
                    },
                },
            }
        }
    if url.startswith("gs://"):
        access_key, secret_key = credentials.split(":")
        return {
            "gcp": {
                "url": url,
                "credentials": {
                    "type": "ACCESS_KEY_PAIR",
                    "access_key_pair": {
                        "access_key": access_key,
                        "secret_key": secret_key,
                    },
                },
            }
        }
    return {
        "azure": {
            "url": url,
            "credentials": {
                "type": "ACCOUNT_KEY",
                "account_key": {"secret_key": credentials},
            },
        }
    }


load_dotenv()

project_id = os.environ.get("SINCH_PROJECT_ID") or "MY_PROJECT_ID"
key_id = os.environ.get("SINCH_KEY_ID") or "MY_KEY_ID"
key_secret = os.environ.get("SINCH_KEY_SECRET") or "MY_KEY_SECRET"
sinch_number = os.environ.get("SINCH_NUMBER") or "MY_SINCH_NUMBER"
destination_number = (
    os.environ.get("DESTINATION_NUMBER") or "MY_DESTINATION_NUMBER"
)
storage_destination_url = (
    os.environ.get("STORAGE_DESTINATION_URL") or "MY_STORAGE_DESTINATION_URL"
)
storage_credentials = (
    os.environ.get("STORAGE_CREDENTIALS") or "MY_STORAGE_CREDENTIALS"
)

storage_destination = build_storage_destination(
    storage_destination_url, storage_credentials
)

sinch_client = SinchClient(
    project_id=project_id,
    key_id=key_id,
    key_secret=key_secret,
)

# SVAML commands: dial -> on answer start recording and play a recording notice
# -> on hangup stop recording, which uploads the file to the storage bucket
commands = CommandsSequenceCreator().dial(
    destination_number,
    from_=sinch_number,
    name="recorded-call",
    timeout_duration_seconds=30,
    max_duration_seconds=3600,
    on_answer=CommandsSequenceCreator()
    .recording(
        Recording.options(
            storage_destination,
            format="MP3",
            recording_type="COMBINED",
            transcription_options={"is_enabled": True, "locale": "en-US"},
        ),
        name="main-recording",
    )
    .text(
        "This call is being recorded.",
        "Emma",
        name="recording-notice",
    ),
    on_hangup=CommandsSequenceCreator().stop_recording("main-recording"),
)

print(
    f"Calling {destination_number} with recording enabled "
    f"({storage_destination_url}) ..."
)

response = sinch_client.voice.v2.calls.start(commands=commands)

print(f"Call created with recording:\n{response}")
print(f"Recording will be uploaded to: {storage_destination_url}")
