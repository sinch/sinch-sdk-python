"""
Sinch Python Snippet

This snippet is available at https://github.com/sinch/sinch-sdk-python/tree/main/examples/snippets
"""

import os

from dotenv import load_dotenv

from sinch import SinchClient
from sinch.domains.voice.helpers.v2.svaml import CommandsSequenceCreator

load_dotenv()

sinch_client = SinchClient(
    project_id=os.environ.get("SINCH_PROJECT_ID") or "MY_PROJECT_ID",
    key_id=os.environ.get("SINCH_KEY_ID") or "MY_KEY_ID",
    key_secret=os.environ.get("SINCH_KEY_SECRET") or "MY_KEY_SECRET",
)

# The parameters for the batch calls, specifying the recipient phone numbers
parameters = [
    {"to_number": "RECIPIENT_PHONE_NUMBER_1"},
    {"to_number": "RECIPIENT_PHONE_NUMBER_2"},
]

# The SVAML commands to validate: dial out to the recipients specified in the parameters
commands = CommandsSequenceCreator().dial(
    "@to_number",
    name="Python_SDK_Snippet_Call",
    on_answer=CommandsSequenceCreator().text(
        "Hello, your call is now connected.", "Emma"
    ),
)

response = sinch_client.voice.v2.svaml.validate_batch(
    commands=commands, parameters=parameters
)

print(f"Successfully validated SVAML batch payload.\n{response}")
