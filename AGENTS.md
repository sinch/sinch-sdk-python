<!-- DRAFT for github.com/sinch/sinch-sdk-python (main @ d081d78). Proposed path: /AGENTS.md. Not written to the repo. -->
# AGENTS.md: Sinch Python SDK

Instructions for AI coding agents that use or change this SDK. For the Sinch documentation map, read https://developers.sinch.com/llms.txt. For rules that apply to every Sinch API, read https://developers.sinch.com/AGENTS.md.

## What this SDK covers

The `sinch` package on PyPI is the Python client for the Sinch REST APIs: Conversation API, Numbers API, Number Lookup API and Voice API v2 (preview). It also includes the SMS API, which has reached end of sale. Use the Conversation API for SMS in new work.

## Install and create a client

```bash
pip install sinch
```

```python
import os
from sinch import SinchClient

sinch_client = SinchClient(
    project_id=os.environ["SINCH_PROJECT_ID"],
    key_id=os.environ["SINCH_KEY_ID"],
    key_secret=os.environ["SINCH_KEY_SECRET"],
    transform_kwargs_casing=False,  # recommended for new integrations
)
```

- Read credentials from environment variables or a secret manager. Never hard-code, print or log `key_secret`, and never ask the user to paste it into the chat.
- The Conversation API is regional. Pass `conversation_region` (see the README section "Conversation API").
- Some APIs use other credentials or need extra parameters. Check the README section for the API before the first call.

## Lists and pagination

List methods return a `Paginator`. To get every item, iterate with `.iterator()`. It fetches the next pages as you go:

```python
for number in sinch_client.numbers.list(region_code="US", number_type="LOCAL").iterator():
    print(number.phone_number)
```

Use `.content()` for the current page only, and `.next_page()` to step one page at a time.

## Enum-like parameters

Parameters such as `number_type` (`"MOBILE"`, `"LOCAL"`, `"TOLL_FREE"`) and `number_search_pattern` (`"START"`, `"CONTAINS"`, `"END"`) are typed `Union[Literal[...], StrictStr]`. Use one of the listed literals. Other strings are accepted only so that new API values keep working.

## Errors, rate limits and retries

- Every SDK error is a `SinchException` (`sinch.core.exceptions`). APIs have their own subclasses, for example `NumbersException`.
- HTTP 429 responses are retried by `RetryConfiguration`: by default up to 3 retries, honouring `Retry-After` and otherwise using exponential backoff. Don't add your own retry loop on top. Change the policy with `retry_configuration` if needed.
- Don't retry other 4xx errors unchanged.

## Rules

- Ask the user before any call that sends a message, places a call, rents or releases a number, or may cost money.
- Start with a read-only call (for example `sinch_client.numbers.list(...)`) to check the credentials.

## Working on this repo

- Code is in `sinch/`, tests in `tests/`, examples in `examples/snippets/`.
- Don't change public method signatures or return types without a major version. See `MIGRATION_GUIDE.md` and `CHANGELOG.md`.
