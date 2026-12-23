# Sinch Python SDK

[![Python](https://img.shields.io/badge/python-blue.svg)](https://www.python.org/) [![Latest Release](https://img.shields.io/pypi/v/sinch?label=sinch&labelColor=FFC658)](https://pypi.org/project/sinch/) [![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](https://github.com/sinch/sinch-sdk-python/blob/main/LICENSE)

Official Python SDK for the Sinch REST APIs: Conversation API (SMS, RCS, WhatsApp and more), Numbers API, Number Lookup API and Voice API.

Here you'll find documentation related to the Sinch Python SDK, including how to install it, initialize it, and start developing Python code using Sinch services.

To use Sinch services, you'll need a Sinch account and access keys. You can sign up for an account and create access keys at [dashboard.sinch.com](https://dashboard.sinch.com).


## Table of contents:

- [Prerequisites](#prerequisites)
- [Version support](#version-support)
- [Documentation](#documentation)
- [Installation](#installation)
- [Supported APIs](#supported-apis)
- [Getting started](#getting-started)
- [Logging](#logging)
- [Retry configuration](#retry-configuration)
- [Transport settings](#transport-settings)
- [Low-level HTTP client](#low-level-http-client)
- [Handling Exceptions](#handling-exceptions)
- [Custom HTTP client implementation](#custom-http-client-implementation)
- [Third-party dependencies](#third-party-dependencies)
- [Examples](#examples)
- [Changelog and Migration](#changelog--migration)
- [License](#license)
- [Contact](#contact)


## Prerequisites

- [Python](https://www.python.org/) in one of the supported versions - [3.9](https://www.python.org/downloads/release/python-390/), [3.10](https://www.python.org/downloads/release/python-3100/), [3.11](https://www.python.org/downloads/release/python-3110/), [3.12](https://www.python.org/downloads/release/python-3120/), [3.13](https://www.python.org/downloads/release/python-3130/), [3.14](https://www.python.org/downloads/release/python-3140/), [3.15](https://www.python.org/downloads/release/python-3150/)
- [pip](https://pip.pypa.io/en/stable/)
- [Sinch account](https://dashboard.sinch.com/)

> **Warning**:
> This SDK is intended for server-side (backend) use only. Do not use it in front-end or client-side applications (web, mobile, or desktop), regardless of language or framework. Doing so can expose your Sinch credentials to end-users.

## Version support

This SDK follows [Semantic Versioning](https://semver.org/) for version numbering. 
SemVer defines what changes are allowed in each type of release (major, minor, patch) but does not define a support or patching policy.

This section describes the support policy for this project.

**Release cadence**

A new major version will not be released until at least 6 months after the previous major version.

**Support policy**

Patches are published only for the latest minor release within each supported major version. For example: if version 2.0 exists and 2.1.0 is released, patches will be applied to 2.1.x only. Users on 2.0.x will no longer receive patches and must upgrade to 2.1.x to get bug fixes and security updates.

| Version | Status | Support | Timeline |
|---------|--------|---------|----------|
| **Current major** (latest released) | Fully supported | All new features, bug fixes, and security fixes | Ongoing |
| **Previous major** | Maintenance | Critical bug fixes and security fixes only, no new features | Begins when current major is released; ends when next major is released or 1 year from current release, whichever comes first |
| **Older majors** | End-of-Life (EOL) | No patches or support | — |

**What are critical bug fixes?**

For the previous major version, we apply patches for:
- Security vulnerabilities
- Data loss risks
- Breaking compatibility issues

**If you're using an unsupported version**

We recommend upgrading to a supported version to receive ongoing security and stability updates. Bug reports against unsupported versions are not prioritized and may not be addressed.

**Dependency security updates**

We assess dependency vulnerabilities by severity level. High and Critical vulnerabilities (CVSS score ≥ 7.0) are backported to the latest minor release of both the current and previous major versions. Medium and Low severity vulnerabilities (CVSS < 7.0) are applied to the current major version only.

## Documentation

For more information on the SDK, refer to the dedicated [Python SDK documentation](https://developers.sinch.com/docs/sdks/python).

For the SDK's programmatic API surface, see the online [SDK reference](https://developers.sinch.com/sdk/sinch-sdk-python/latest).

For broader Sinch product documentation, including the underlying REST APIs, visit the official [Sinch developer portal](https://developers.sinch.com/).

## Installation

Run the following command to install the SDK:

```bash
pip install sinch
```


## Supported APIs


| API Category      | API Name                    |
|-------------------|-----------------------------|
| Messaging         | [Conversation API](https://developers.sinch.com/docs/conversation/)   |
|                   | [SMS API](https://developers.sinch.com/docs/sms/)     |
| Numbers           | [Numbers API](https://developers.sinch.com/docs/numbers/)                   |
| Verification      | [Number Lookup API](https://developers.sinch.com/docs/number-lookup-api-v2/) |
| Voice             | [Voice API v2](https://developers.sinch.com/docs/voice-2.0) (preview/beta) |

> **Note:** The SMS API is end-of-sale. New integrations should use the [Conversation API](https://developers.sinch.com/docs/conversation/) instead, which supports SMS and many other channels.


## Getting started


### Client initialization

To start using the SDK, initialize the main client class. This client gives you access to all the SDK services:

```python
import os
from sinch import SinchClient

# Warning: not all APIs support project authentication. Check the section for each API before using this snippet.

sinch_client = SinchClient(
    project_id=os.environ["SINCH_PROJECT_ID"],
    key_id=os.environ["SINCH_KEY_ID"],
    key_secret=os.environ["SINCH_KEY_SECRET"],
)
```

Get `project_id`, `key_id` and `key_secret` from the [Access keys](https://dashboard.sinch.com/settings/access-keys) page in your Sinch dashboard (`key_secret` is shown only once, at creation time). It's highly recommended to not hardcode these credentials: load them from environment variables for local development, and from a secret manager in production.

This snippet is the common starting point for every API. Some APIs have a different initialization or need extra parameters (for example, a region), see the section for each API.

### Extra fields casing conversion

Every request and response model in the SDK only declares the fields defined by the Sinch APIs. Any other key you pass in on a request, or that the API returns in a response, is considered an extra field. Extra fields are always accepted: on a request they are always sent in the request body, and on a response model they are exposed as regular attributes.

By default, these extra fields are automatically converted to the API's casing standard. So for camelCase APIs, extra fields are converted to camelCase, and for snake_case APIs, extra fields are converted to snake_case.

From version 2.2.0, you can disable this conversion by setting `transform_kwargs_casing` to `False`, so extra fields pass through exactly as given in both directions: the field set on a request is sent as-is in the request body, and the field name returned by the API is exposed as-is on the response model.

```python
sinch_client = SinchClient(
    project_id=os.environ["SINCH_PROJECT_ID"],
    key_id=os.environ["SINCH_KEY_ID"],
    key_secret=os.environ["SINCH_KEY_SECRET"],
    transform_kwargs_casing=False,
)
```

> **Recommendation:** Set `transform_kwargs_casing=False` in new integrations. This will become the only behavior in 3.0, where extra fields will always pass through unchanged and the flag will be removed.

### Conversation API

The Conversation API is regionalized. To use this API, the `conversation_region` parameter is required:

```python
sinch_client = SinchClient(
    project_id=os.environ["SINCH_PROJECT_ID"],
    key_id=os.environ["SINCH_KEY_ID"],
    key_secret=os.environ["SINCH_KEY_SECRET"],
    conversation_region="eu",
)
```

#### Sinch Events

The Conversation API delivers asynchronous Sinch Events to the Event Destination URL you configure for your app in the [Conversation dashboard](https://dashboard.sinch.com/convapi/apps). `validate_authentication_header` confirms a request comes from Sinch and `parse_event` turns its payload into a typed event object; `headers` and `raw_body` are the incoming request's headers and raw body:

```python
sinch_events = sinch_client.conversation.sinch_events(SINCH_EVENT_SECRET)
is_valid = sinch_events.validate_authentication_header(headers=headers, json_payload=raw_body)
event = sinch_events.parse_event(raw_body, headers)
```

`SINCH_EVENT_SECRET` is optional and set per app in the [Conversation dashboard](https://dashboard.sinch.com/convapi/apps). `parse_event` works without validating the request, but then its origin can't be verified, so calling `validate_authentication_header` (which returns `True`/`False`) is recommended in production.

You can find a complete example in [examples/sinch_events/conversation_api](https://github.com/sinch/sinch-sdk-python/blob/main/examples/sinch_events/conversation_api).

### SMS API

> **Warning:** the SMS API is end-of-sale. For new integrations, prefer the [Conversation API](#conversation-api).

The SMS API is regionalized: set `sms_region` to the region where your SMS account is hosted. The accepted values are `us`, `eu`, `au`, `br` and `ca`, and the region also determines which credentials you can use:

- **Project access keys** — available only in the `us` and `eu` regions. Use the same `project_id`, `key_id` and `key_secret` as the common client, plus `sms_region`:

```python
sinch_client = SinchClient(
    project_id=os.environ["SINCH_PROJECT_ID"],
    key_id=os.environ["SINCH_KEY_ID"],
    key_secret=os.environ["SINCH_KEY_SECRET"],
    sms_region="us",
)
```

> **SMS authentication for new projects**
>
> Projects created after the SMS API end-of-sale (`15/04/26`) cannot use
> project access keys — the SMS API requests return `401 Unauthorized`.
>
> If you encounter this issue, consider the following options:
>
> 1. Use service plan credentials (`service_plan_id` + `sms_api_token`)
> 2. Use the Conversation API, which works with project access keys.
> 3. Contact your account manager


- **Service plan** — available in all regions (`us`, `eu`, `au`, `br`, `ca`). Use a `service_plan_id` and `sms_api_token`, both available on the [Service APIs dashboard](https://dashboard.sinch.com/sms/api/services):

```python
sinch_client = SinchClient(
    service_plan_id=os.environ["SINCH_SERVICE_PLAN_ID"],
    sms_api_token=os.environ["SINCH_SMS_API_TOKEN"],
    sms_region="us",
)
```

> **Note:** if you use both the SMS and the [Conversation API](#conversation-api)
> from the same client, set `sms_region` and `conversation_region` to the same
> region. Mismatched regions cause delivery failures.

#### Sinch Events

The SMS API delivers asynchronous Sinch Events to an Event Destination, whose URL is set per batch with the `event_destination_target` parameter on the send, update and replace operations (for example `sinch_client.sms.batches.send_sms`). `validate_authentication_header` confirms a request comes from Sinch and `parse_event` turns its payload into a typed event object; `headers` and `raw_body` are the incoming request's headers and raw body:

```python
sinch_events = sinch_client.sms.sinch_events(SINCH_EVENT_SECRET)
is_valid = sinch_events.validate_authentication_header(headers=headers, json_payload=raw_body)
event = sinch_events.parse_event(raw_body, headers)
```

Signature authentication for SMS events must be enabled for your account by your account manager; until then the signature headers are absent and `parse_event` can be used on its own. See the [SMS events documentation](https://developers.sinch.com/docs/sms/api-reference/sms/tag/Webhooks/#tag/Webhooks/section/Callbacks).

You can find a complete example in [examples/sinch_events/sms_api](https://github.com/sinch/sinch-sdk-python/blob/main/examples/sinch_events/sms_api).

### Numbers API

The Numbers API needs no extra parameters, use the [common client](#client-initialization) based in project authentication shown above.

#### Sinch Events

The Numbers API delivers asynchronous Sinch Events to the Event Destination you configure through `sinch_client.numbers.event_destinations`. `validate_authentication_header` confirms a request comes from Sinch and `parse_event` turns its payload into a typed event object; `headers` and `raw_body` are the incoming request's headers and raw body:

```python
sinch_events = sinch_client.numbers.sinch_events(SINCH_EVENT_SECRET)
is_valid = sinch_events.validate_authentication_header(headers=headers, json_payload=raw_body)
event = sinch_events.parse_event(raw_body, headers)
```

`SINCH_EVENT_SECRET` is the value configured on the Event Destination. `parse_event` works without validating the request, but then its origin can't be verified, so calling `validate_authentication_header` is recommended in production.

You can find a complete example in [examples/sinch_events/numbers_api](https://github.com/sinch/sinch-sdk-python/blob/main/examples/sinch_events/numbers_api).

### Number Lookup API

The Number Lookup API needs no extra parameters, use the [common client](#client-initialization) based in project authentication shown above.


### Voice API

> **Note:** Support for the Voice API v2 is currently in preview/beta.

The Voice API needs no extra parameters, use the [common client](#client-initialization) based in project authentication shown above.


### Your First Request

Once your client is configured, you can send your first message. The example below uses the Conversation API to send a simple text message over SMS. Replace CONVERSATION_APP_ID with your app ID and RECIPIENT_PHONE_NUMBER with the recipient's phone number:

```python
response = sinch_client.conversation.messages.send(
    app_id="CONVERSATION_APP_ID",
    message={
        "text_message": {
            "text": "[Python SDK: Conversation Message] Sample text message",
        },
    },
    recipient_identities=[
        {
            "channel": "SMS",
            "identity": "RECIPIENT_PHONE_NUMBER",
        }
    ],
)

print(f"Successfully sent message.\n{response}")
```

## Logging

Logging configuration for this SDK utilizes following hierarchy:
1. If no configuration was provided via `logger_name` or `logger` configurable, SDK will inherit configuration from the root logger with the `Sinch` prefix.
2. If `logger_name` configurable was provided, SDK will use logger related to that name. For example: `myapp.sinch` will inherit configuration from the `myapp` logger.
3. If `logger` (logger instance) configurable was provided, SDK will use that particular logger for all its logging operations.

If all logging returned by this SDK needs to be disabled, usage of `NullHandler` provided by the standard `logging` module is advised.

## Retry configuration

When an API call or OAuth token request returns HTTP 429 (Too Many Requests), the SDK retries automatically. Configure this via `RetryConfiguration`, passed to `SinchClient` as `retry_configuration`; the same settings apply to product API calls and token fetches.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `retry_policy` | `RetryPolicy` | `RetryPolicy.DEFAULT` | `DEFAULT`: honor `Retry-After` when present, otherwise exponential backoff. `RETRY_AFTER`: retry only when a usable `Retry-After` header is present. `BACKOFF`: ignore `Retry-After` and use full-jitter exponential backoff. `NONE`: disable automatic retries. |
| `max_retries` | `int` | `3` | Maximum retries after the first attempt before the error is surfaced to the caller. Must be zero or greater. |
| `backoff_growth` | `int` | `4` | Growth factor for the backoff ceiling (`1000ms * backoff_growth^attempt`). The wait is a random value between 0 and that ceiling. Must be one or greater. |

`Retry-After` may be a delay in seconds or an HTTP-date (RFC 7231). A small jitter (0–250 ms) is added so concurrent clients do not retry in lockstep. Invalid values are rejected.

### Retry settings

```python
from sinch import SinchClient
from sinch.core.clients.retry_configuration import RetryConfiguration
from sinch.core.enums import RetryPolicy

sinch = SinchClient(
    ...,
    retry_configuration=RetryConfiguration(
        retry_policy=RetryPolicy.BACKOFF,
        max_retries=5,
        backoff_growth=2,
    ),
)
```

### Disable Retry Policy

To disable automatic retries (for example when an outer HTTP layer already honors `Retry-After`):

```python
from sinch import SinchClient
from sinch.core.clients.retry_configuration import RetryConfiguration
from sinch.core.enums import RetryPolicy

sinch = SinchClient(
    ...,
    retry_configuration=RetryConfiguration(retry_policy=RetryPolicy.NONE),
)
```

## Transport settings

`SinchClient` accepts optional transport-level settings through `TransportSettings`, passed as `transport_settings`. They apply to product API calls and to OAuth token fetches.

| Field | Type | Default | Description |
|-------|------|---------|-------------|
| `timeout_seconds` | `int` or `float` | `60` | HTTP I/O timeout in seconds, applied to both connect and read. Pass `0` to disable the timeout. Negative values are rejected. |
| `use_sinch_auth` | `bool` | `True` | When `True`, the SDK authenticates the requests. Set `False` to disable Sinch authentication: whatever the authentication method, no `Authorization` header is added and no credentials are required.

> **Note:** When `transport_settings` is not provided, the SDK keeps its previous timeout of 10 seconds. When provided, its `timeout_seconds` (default `60`) applies. `Configuration.connection_timeout` is deprecated in favor of `transport_settings.timeout_seconds` and will be removed in 3.0.

### Timeout

```python
from sinch import SinchClient
from sinch.core.clients.transport_settings import TransportSettings

sinch = SinchClient(
    ...,
    transport_settings=TransportSettings(timeout_seconds=30),
)
```

### Disable Sinch OAuth

```python
from sinch import SinchClient
from sinch.core.clients.transport_settings import TransportSettings

sinch = SinchClient(
    ...,
    transport_settings=TransportSettings(use_sinch_auth=False),
)
```

## Low-level HTTP client

`sinch.http` sends raw HTTP requests to any Sinch API, including the endpoints not covered by the SDK yet. The SDK still takes care of:
- the authentication (`project_id` is not required: it is part of the URL), picked from the client credentials:
  - OAuth2 and its token cache when `key_id` and `key_secret` are set: it has priority, any other credentials are ignored
  - otherwise the SMS API token, when `service_plan_id` and `sms_api_token` are set
- the HTTP 429 retries (see [Retry configuration](#retry-configuration))
- the timeout and the `User-Agent` header, whose auxiliary flag ends with `http` for these requests

Everything else is up to the caller: the URL, the query string and a `str` or `bytes` body are sent **untouched**. The URL is not validated, and the only change to the query string is the leading `?`, added when missing.

```python
from urllib.parse import urlencode

from sinch import SinchClient
from sinch.core.clients.request_options import RequestOptions
from sinch.core.clients.retry_configuration import RetryConfiguration
from sinch.core.enums import RetryPolicy

sinch = SinchClient(key_id=key_id, key_secret=key_secret)

response = sinch.http.get(
    f"https://numbers.api.sinch.com/v1/projects/{project_id}/activeNumbers",
    # pre-encoded; the leading "?" is added when missing
    query_params=urlencode({"regionCode": "US", "type": "LOCAL", "pageSize": 5}),
    headers={"accept": "application/json"},
)
active_numbers = response.content.as_json()

sinch.http.post(
    f"https://lookup.api.sinch.com/v2/projects/{project_id}/lookups",
    body='{"number": "+14045001000"}',
    headers={"content-type": "application/json"},
    # request level overrides
    options=RequestOptions(
        timeout_seconds=10,
        retry_configuration=RetryConfiguration(retry_policy=RetryPolicy.NONE),
    ),
)
```

| Method | Body |
|--------|------|
| `get(url, ...)` / `delete(url, ...)` | none |
| `post(url, body=None, ...)` / `put(...)` / `patch(...)` | optional: `str`, `bytes` or an `HttpBody`. A `str` or `bytes` body requires the `content-type` header: a `ValidationException` is raised without it. Bytes are sent untouched, and a string is encoded with the charset of the `content-type` header (UTF-8 when there is none or it is unknown). An `HttpBody` (`JsonBody`, `UrlEncodedBody`, `MultipartBody` or `FilePart`, from `sinch.core.models.http_body`) is encoded by the SDK, which sets its `content-type`. |
| `post_form_data(url, form_params, ...)` | a mapping of `str`, `bytes`, `int`, `float`, `bool`, `FilePart` or lists of them, sent as `multipart/form-data` (the SDK sets the `content-type` with its boundary). A `None` value is omitted. |

Every method also accepts, as keyword arguments:
- `query_params`: the pre-encoded query string, the leading `?` being optional.
- `headers`: a mapping, or `(name, value)` pairs to repeat a header. The default transport sends the values of a repeated header joined with `", "`.
- `options`: a `RequestOptions` (from `sinch.core.clients.request_options`) overriding the client settings for this call only.

| Option | Default | Description |
|--------|---------|-------------|
| `use_sinch_auth` | `transport_settings.use_sinch_auth` | `False` sends the request without any `Authorization` header: set your own. Since the client setting is only the default, a single call can enable the authentication as long as credentials are set. |
| `timeout_seconds` | `transport_settings.timeout_seconds` | HTTP I/O timeout in seconds, `0` to disable it. A custom transport must read `HttpRequest.timeout_seconds` for it to apply. |
| `retry_configuration` | `retry_configuration` of the client | Replaces the whole retry configuration for this call. |

The returned `HTTPResponse` (from `sinch.core.models.http_response`) exposes `status`, `headers` (case-insensitive names, multiple values) and `content`, fully loaded in memory: `as_string()`, `as_bytes()` or `as_json()`. A status >= 400 is raised as an `HttpException` (from `sinch.domains.http.api.v1.exceptions`), whose `http_response` can still be read.


## Handling exceptions

Each API throws a custom, API related exception for an unsuccessful backed call.

Example for Numbers API:

```python
from sinch.domains.numbers.api.v1.exceptions import NumbersException

try:
    paginator = sinch_client.numbers.list(
        region_code="US",
        number_type="LOCAL",
    )
except NumbersException as err:
    pass
```

For handling all possible exceptions thrown by this SDK use `SinchException` (superclass of all Sinch exceptions) from `sinch.core.exceptions`.

## Custom HTTP client implementation

By default, the HTTP implementation uses the `requests` library.

To use a custom HTTP client, assign your transport to the client's configuration after initialization.

Custom transports must extend `HTTPTransport` and implement the `send_request` method. It receives an `HttpRequest` that is already prepared and authenticated, and returns an `HTTPResponse`. The base class handles OAuth token refresh and retries.

`HttpRequest` exposes:
- `method`: the HTTP method.
- `url`: the absolute URL, without query parameters.
- `query_parameters`: the URL-encoded query string, including the leading `?`, or `""`.
- `headers`: an `HttpHeaders`, a case-insensitive mapping that keeps repeated headers.
- `content`: the body as an `HttpContent`, with its `Content-Type` header already set, or `None` when there is no body. Use `content.as_bytes()` to get the raw bytes to send.

The following example replaces the default `requests` backend with `httpx` and routes traffic through an authenticated proxy:

```python
import httpx
from sinch import SinchClient
from sinch.core.ports.http_transport import HTTPTransport
from sinch.core.models.http_headers import HttpHeaders
from sinch.core.models.http_request import HttpRequest
from sinch.core.models.http_response import HTTPResponse


class MyHTTPImplementation(HTTPTransport):
    def __init__(self, sinch, proxy_url, proxy_user, proxy_password):
        super().__init__(sinch)
        self.http_client = httpx.Client(
            proxy=f"http://{proxy_user}:{proxy_password}@{proxy_url}"
        )

    def send_request(self, request_data: HttpRequest) -> HTTPResponse:
        response = self.http_client.request(
            method=request_data.method,
            url=request_data.url + request_data.query_parameters,
            content=request_data.content.as_bytes() if request_data.content is not None else None,
            headers=request_data.headers.multi_items(),
            timeout=request_data.timeout_seconds or None,
        )

        return HTTPResponse(
            status=response.status_code,
            headers=HttpHeaders(response.headers.multi_items()),
            content=response.content,
        )


sinch_client = SinchClient(
    key_id="key_id",
    key_secret="key_secret",
    project_id="some_project",
)
sinch_client.configuration.transport = MyHTTPImplementation(
    sinch_client,
    proxy_url="proxy.example.com:8080",
    proxy_user="proxy_user",
    proxy_password="proxy_password",
)
```

> **Note:** Asynchronous HTTP clients are not supported. The transport must be
> a synchronous implementation.


## Third-party dependencies
The SDK relies on the following third-party dependencies:
- [requests](https://requests.readthedocs.io/): HTTP client used as the default transport for all API calls.
- [pydantic](https://docs.pydantic.dev/): Data validation and serialization for request and response models.

## Examples

You can find:
 - a Python example of each request in the [examples/snippets](https://github.com/sinch/sinch-sdk-python/blob/main/examples/snippets) folder.
 - getting started guides for specific use cases in the [examples/getting-started](https://github.com/sinch/sinch-sdk-python/blob/main/examples/getting-started) folder.
 - server-side event handling examples in the [examples/sinch_events](https://github.com/sinch/sinch-sdk-python/blob/main/examples/sinch_events) folder.

## Changelog & Migration

For information about the latest changes in the SDK, please refer to the [CHANGELOG](https://github.com/sinch/sinch-sdk-python/blob/main/CHANGELOG.md) file
and the [MIGRATION_GUIDE](https://github.com/sinch/sinch-sdk-python/blob/main/MIGRATION_GUIDE.md) for instructions on how to update your code when upgrading to a new major version of the SDK.

## License

This project is licensed under the Apache License. 

See the [LICENSE](https://github.com/sinch/sinch-sdk-python/blob/main/LICENSE) file for the license text.


## Contact

Developer Experience engineering team: [team-developer-experience@sinch.com](mailto:team-developer-experience@sinch.com)

