# Changelog

All notable changes to the **Sinch Python SDK** are documented in this file.

> **Tag legend**
> - `[feature]` — new capability
> - `[fix]` — bug fix
> - `[deprecation notice]` — will be removed in a future release
> - `[dependency]` — third-party library update
> - `[doc]` — documentation only
> - `[test]` — test coverage
> - `[refactor]` — internal restructuring
> - `[releasing]` — release infrastructure
> - `[design]` — API design change
> - `[breaking change]` — change that can break existing code
> - `[tech]` — technical improvement

---

## v2.6.0 – Unreleased

### SDK

- **[feature]** Python 3.15 support.

### Conversation

- **[feature]** Conversation Sinch Events: `ConversationSinchEventBase` adds optional `channel_metadata`.
- **[feature]** Event Destinations: `EventDestinationTriggerType` adds the `MESSAGE_OBSERVED` trigger.
- **[feature]** Conversation Sinch Events: `parse_event` returns `MessageObservedEvent` for `MESSAGE_OBSERVED`.
- **[feature]** Events: `send` and `conversations.inject_event` accept `thread_control_event`.

### Voice

- **[feature]** Voice V2 Batches: `BatchSummaryResponse` adds `failed`, the count of sessions never queued.
- **[feature]** Voice V2 Batches: `SessionState` adds `FAILED`, for sessions whose parameters produced invalid commands.
- **[feature]** Voice V2 `Call` adds optional `call_headers`.
- **[feature]** Voice V2 SVAML: new `sendDtmf` command (`SendDtmfCommand`, `SendDtmfCommandDict`).
- **[feature]** Voice V2 SVAML: `BridgeCallCommand` adds optional `call_name` to pick the call leg.
- **[feature]** Voice V2 SVAML: `AmdEvents` adds `on_failure`, run when the AMD detection fails.
- **[feature]** Voice V2 SVAML: `TranscriptionOptions` adds `destination` (`RecordingDestination`).
- **[feature]** Voice V2 SVAML: `RecordingOptions.destination` accepts a `RecordingDestination` (`aws`, `gcp`, `azure` or `https`), and `RecordingDestination` resolves to `RecordingDestinationAws`, `RecordingDestinationGcp`, `RecordingDestinationAzure` or `RecordingDestinationHttps`.
- **[breaking change]** Voice V2 API (public preview): `recordingOptions.destination` is now an object (`aws`, `gcp`, `azure` or `https`) instead of the string `AWS`, `GCP` or `AZURE`, and the API no longer accepts the string, nor `destinationUrl` and `credentials` as the way to set the storage. This is a breaking change of the API, not of the SDK: the SDK keeps accepting the old form, but a request built with it is rejected by the API, so migrate to `destination` as an object.
- **[deprecation notice]** Voice V2 `Recording.options(destination, url, credentials)` with `destination` as a string (`AWS`, `GCP`, `AZURE`) is deprecated in favour of `Recording.options(destination)` with a `RecordingDestinationDict`. Both forms are accepted, but the deprecated one is sent as is and the Voice API rejects it, so migrate your calls. It will be removed in 3.0. Example: `Recording.options("AWS", "s3://bucket/path", "ACCESS_KEY:SECRET_KEY:REGION")` becomes `Recording.options({"aws": {"url": "s3://bucket/path", "region": "REGION", "credentials": {"type": "ACCESS_KEY_PAIR", "access_key_pair": {"access_key": "ACCESS_KEY", "secret_key": "SECRET_KEY"}}}})`.
- **[deprecation notice]** Voice V2 SVAML: `RecordingOptions.destination` as a string (`AWS`, `GCP`, `AZURE`), `destination_url` and `credentials` are deprecated in favour of a `destination` object. They still work in the models but will be removed in a future release.
- **[feature]** Voice V2 Sinch Events: `EventType` adds the `call.amd.failed` event.
- **[feature]** Voice V2 SVAML: `AmdEvents` adds `on_no_beep`, run when a machine is detected but no beep is.
- **[feature]** Voice V2 Sinch Events: `EventType` adds the `call.amd.no_beep` event.
- **[feature]** Voice V2 SVAML helpers: new `Calls.send_dtmf()` and `CommandsSequenceCreator.send_dtmf()`; `Calls.bridge_call()` takes the optional `call_name`; `Amd.activate()` takes `on_no_beep` and `on_failure`.
- **[feature]** Voice V2 SVAML: new `Svaml.validate_call()` (`POST /svaml/validate/calls`) to validate the SVAML of a single call.
- **[feature]** Voice V2 SVAML: new `Svaml.validate_batch()` (`POST /svaml/validate/batches`) to validate the SVAML of a batch of calls (`SvamlBatchInput`, `ValidateSvamlBatchRequest`).
- **[deprecation notice]** Voice V2: `Svaml.validate()` is deprecated in favour of `Svaml.validate_call()`; it still works but will be removed in 3.0.
- **[feature]** Voice V2 Calls: new `Calls.logs.list()` (`GET /calls/{callId}/logs`) to list the log entries of a call.
- **[feature]** Voice V2 `CallResult` adds `NOT_ANSWERED` and `CANCELLED`, now returned by the API.
- **[deprecation notice]** Voice V2 `CallResult`: `NO_ANSWER`, `CANCEL` deprecated, removed in 3.0.

---

## v2.5.0 – 2026-11-19

### SDK

- **[feature]** `SinchClient` adds transport level settings via `transport_settings=TransportSettings(...)` (from `sinch.core.clients.transport_settings`): `timeout_seconds` (default `60`, `0` disables it) and `use_sinch_auth` (default `True`). With `use_sinch_auth=False`, the SDK adds no `Authorization` header, and requires no credentials. APIs whose URL contains the `project_id` still require it.
- **[deprecation notice]** `Configuration.connection_timeout` is deprecated in favor of `transport_settings.timeout_seconds` and will be removed in 3.0. When `transport_settings` is not provided, the timeout stays at 10 seconds as before. When provided, its `timeout_seconds` applies.
- **[design]** Custom `HTTPTransport`: `send_request` now receives the shared Sinch SDK `HttpRequest` (`method`, `url`, `query_parameters`, `headers`, `content`, `timeout_seconds`) and returns an `HTTPResponse` (`status`, `headers`, `content`). The query string arrives already encoded with its leading `?`, the body as an `HttpContent` (`as_bytes()`), and headers as a case-insensitive, multi-value `HttpHeaders`.
- **[deprecation notice]** The 2.x transport names are deprecated and will be removed in 3.0:
  - `HttpRequest`: `http_method` → `method`, `request_body` → `content`, `query_params` → `query_parameters`, `auth` → the `Authorization` header.
  - `HTTPResponse`: `status_code` → `status`, `body` → `content.as_json()`, both as constructor arguments and as attributes.
  - `HTTPTransport.deserialize_json_response` → `HTTPResponse.content.as_json()`.

### HTTP API

- **[feature]** Low-level HTTP client (`sinch.http`): `get`, `delete`, `post`, `put`, `patch` and `post_form_data` call any Sinch API, with the SDK authentication, OAuth token cache and 429 retries. See [Low-level HTTP client](README.md#low-level-http-client).
- **[feature]** Bodies can also be built with `JsonBody`, `UrlEncodedBody`, `MultipartBody` and `FilePart` (from `sinch.core.models.http_body`), which set the `Content-Type`.
- **[feature]** `RequestOptions` (from `sinch.core.clients.request_options`) overrides `timeout_seconds`, `use_sinch_auth` and `retry_configuration` for a single call.
- **[feature]** The returned `HTTPResponse` exposes `status`, `headers` and `content`, read with `as_json()`, `as_string()` or `as_bytes()`. Text is decoded with the charset of the `Content-Type` header, or UTF-8.


---

## v2.4.0 – 2026-10-28

### Conversation

- **[feature]** Conversation Event Destinations API (`sinch.conversation.event_destinations`): `create`, `get`, `list`, `update`, and `delete` operations, with full model, endpoints and unit/e2e test coverage.
- **[feature]** Conversation Events API (`sinch.conversation.events`): `send`, `get`, `list`, and `delete` operations, with full model, endpoints and unit/e2e test coverage.
- **[feature]** Conversation Conversations API (`sinch.conversation.conversations`): `create`, `delete`, `get`, `inject_event`, `inject_message`, `list`, `list_recent`, `stop_active` and `update` operations, with full model, endpoints and unit/e2e test coverage.
- **[feature]** Conversation Consents API (`sinch.conversation.consents`): `list_identities` and `list_audit_records` operations, with full model, endpoints and unit/e2e test coverage.
- **[feature]** Conversation Project Settings API (`sinch.conversation.project_settings`): `create`, `get`, `update` and `delete` operations, with full model, endpoints and unit/e2e test coverage.
- **[feature]** Conversation Capability API (`sinch.conversation.capability`): `lookup` operation, with full model, endpoint and unit/e2e test coverage.
- **[feature]** Conversation Transcoding API (`sinch.conversation.transcoding`): `transcode_message` operation, with full model, endpoint and unit/e2e test coverage.
- **[feature]** Conversation Templates API (`sinch.conversation.templates`): `create`, `get`, `list`, `list_translations`, `update` and `delete` operations, with full model, endpoints and unit/e2e test coverage.
- **[feature]** Conversation Sinch Events: `ConversationSinchEvent.parse_event` parses the remaining events of the API (`MESSAGE_INBOUND_SMART_CONVERSATION_REDACTION`, `EVENT_INBOUND`, `EVENT_DELIVERY`, `CONVERSATION_START`, `CONVERSATION_STOP`, `CONVERSATION_DELETE`, `CONTACT_CREATE`, `CONTACT_DELETE`, `CONTACT_UPDATE`, `CONTACT_MERGE`, `CONTACT_IDENTITIES_DUPLICATION`, `CAPABILITY`, `OPT_IN`, `OPT_OUT`, `CHANNEL_EVENT`, `RECORD_NOTIFICATION`, `UNSUPPORTED` and `SMART_CONVERSATION`), with full model and unit/e2e test coverage.
- **[fix]** `MessageDeliveryReceiptEvent.message_delivery_report` is now required, like the notification field of every other event, so `ConversationSinchEvent.parse_event` resolves a payload with no known notification to `ConversationSinchEventBase` instead of `MessageDeliveryReceiptEvent`.
- **[deprecation notice]** The modules under `sinch.domains.conversation.models.v1.sinch_events.events` (`conversation_sinch_event_base`, `conversation_sinch_event_payload`, `message_inbound_event`, `message_submit_event`, `message_submit_notification`, `inbound_message`, `message_delivery_receipt_event`, `message_delivery_report` and `delivery_status_type`) are kept as re-exports of their new locations and will be removed in 3.0.

---

## v2.3.0 – 2026-10-14

### SDK

- **[fix]** Union fields now resolve to the same model on every supported pydantic version (`>=2.0.0`), since pydantic 2.8 changed its union resolution.
- **[fix]** Fixed an `ImportError` on pydantic < 2.8: `SerializerFunctionWrapHandler` is now imported from `pydantic_core`, which exposes it on every supported version. 
- **[feature]** Response and event payloads that match no known union variant are now parsed as `SinchRawResponse`, which keeps the payload exactly as received, instead of raising a validation error. Request validation is unchanged.
- **[feature]** `sms_region` and `conversation_region` accept the new `SmsRegionEnum` and `ConversationRegionEnum` (from `sinch.core.enums`), in addition to raw strings.

### Voice

- **[feature]** Voice V2 SVAML helpers (`sinch.domains.voice.helpers.v2.svaml`): `Calls`, `Messages`, `Menu`, `Amd`, `Recording`, and `CustomEvents` build the SVAML commands.
- **[feature]** Voice V2 `Destination` helper (`sinch.domains.voice.helpers.v2.destinations`) to build call destinations and origins (`phone`, `sip`, `sip_from`, `stream`, `voice_relay`, and `of` to parse a string). `Calls.dial` also accepts a plain string for `to` and `from_`.
- **[feature]** Voice V2 `CallBehavior` helper (`sinch.domains.voice.helpers.v2.services`) to build the call behavior of a service: `none`, `event_destination`, and `static`.
- **[feature]** Voice V2 `CommandsSequenceCreator` (`sinch.domains.voice.helpers.v2.svaml`): an immutable fluent builder of SVAML command sequences, with one method per command (`answer`, `dial`, `hangup`, `pause`, `bridge_call`, `amd`, `messages`, `stop_messages`, `recording`, `stop_recording`, `custom_events`, `menu`, and `goto_menu`), plus `command` to append any command and `build` to get the list. `text` and `play` append a single message.
- **[feature]** Voice V2 voice catalog: `VoiceName`, `VoiceNameEnum`, and `VoiceNameByLanguageEnum` (voices grouped by language), available in `sinch.domains.voice.models.v2.types`.
- **[feature]** Voice V2 helpers and public methods that take SVAML commands accept either a single command or a list of commands.
- **[design]** Voice V2 parameters and typed dicts holding SVAML commands (`commands`, `on_hangup`, `on_answer`, ...) are now typed as `Sequence` instead of `List`, so a `CommandsSequenceCreator` or a tuple can be passed as well as a list.
- **[design]** Voice V2 `SinchEvents.build_incoming_call_response`: `call_name` and `on_hangup` are now keyword-only, must pass them by name.
- **[design]** Voice V2 menu items: `on_fail` is renamed to `on_failure` in `MenuItem` and `MenuItemDict`, following the API specification.
- **[feature]** Voice V2 `ServiceResponse` exposes `service_secret`, returned by `services.create`, `services.get`, and `services.update`.

---

## v2.2.0 – 2026-09-21

### SDK

- **[design]** Extra fields on request and response models are automatically converted to API standards by default, same as before. A new `Configuration(transform_kwargs_casing=False)` flag disables the conversion so extra fields pass through unchanged, for callers who need that behavior; the flag is transitional and will be removed in 3.0 where extra fields will be passed unchanged by default.
- **[refactor]** Unified request body and query-parameter serialization across all domains behind a new `BaseHTTPEndpoint`. Concrete endpoints now only declare `ENDPOINT_URL`, `HTTP_METHOD`, `HTTP_AUTHENTICATION`, and optional `QUERY_PARAM_FIELDS` / `QUERY_PARAM_FIELDS_EXPLODE_FALSE` / `response_model`; per-domain base classes only implement `_get_origin` and `_raise_for_error`. Body and query-parameter serialization, previously duplicated in each endpoint's `request_body()` / `build_query_params()`, is now centralized in the base class with no change to the wire format.
- **[fix]** Query parameters are now serialized with `mode="json"`, so `date`/`datetime` (and other non-primitive) values are sent in their proper JSON string form instead of being coerced via `str()`. Affects the endpoints with `date`/`datetime` query parameters: `ListBatchesEndpoint`, `ListDeliveryReportsEndpoint`, `ListInboundsEndpoint`, and `ListMessagesEndpoint`.
- **[feature]** Added an `UNSET`/`Unset`/`UnsetOr` sentinel (exported from `sinch.core`) to distinguish an omitted optional parameter from an explicit `None`. New endpoints opt in via `UNSET_SERIALIZATION`, so an explicit `None` is sent as `null` while omitted fields are dropped; already-deployed endpoints keep the legacy behavior until 3.0.
- **[feature]** `HTTP 429` retries are now applied to every endpoint and are configurable via `Configuration(retry_configuration=RetryConfiguration(...))`: `retry_policy` (`RetryPolicy.DEFAULT`/`RETRY_AFTER`/`BACKOFF`/`NONE`), `max_retries` (default `3`), and `backoff_growth` (default `4`).
- **[feature]** `BaseHTTPEndpoint` gains `HEADER_PARAM_FIELDS` / `build_headers()`, mirroring `QUERY_PARAM_FIELDS`, so request-data fields can be declared to be sent as headers. Headers are built once per request and reused unchanged across automatic retries.

### Numbers

- **[refactor]** `voice_configuration`, `sms_configuration`, and `number_pattern` request fields are now typed Pydantic models instead of raw dicts with validators. Added `VoiceConfigurationCustom`/`ScheduledVoiceProvisioningCustom` response variants for unrecognized voice configuration types.
- **[feature]** `parse_event()` now returns a `NumberSinchEventPayload` resolved to one of two new concrete subclasses depending on `resourceType`: `ActiveNumberSinchEvent` (`ACTIVE_NUMBER`) and `NumberOrderSinchEvent` (`NUMBER_ORDER`), both inheriting from `NumberSinchEvent`.
- **[deprecation notice]** `NumberSinchEvent` is deprecated; in 3.0 it will be removed in favour of the concrete subclasses plus `NumberBaseSinchEvent`, which will become the fallback for unrecognized resource types.

### Conversation

- **[feature]** Conversation Apps API: `create`, `get`, `list`, `update`, and `delete` operations, with full model, endpoints and unit/e2e test coverage.
- **[feature]** Conversation Contacts API: `create`, `get`, `list`, `update`, `delete`, `merge`, `get_channel_profile`, and `list_identity_conflicts` operations, with full model, endpoints and unit/e2e test coverage.
- **[feature]**  New field `display_mode` added to `ChoiceOption` and `ChoiceOptionDict` to control whether a choice is transient or persistent in the message bubble.
- **[deprecation notice]** `ConversationProcessingMode` and `ConversationRetentionPolicyType` are deprecated; they are unused by the SDK and will be removed in 3.0.
- **[deprecation notice]** `ConversationMetadataReportView` is deprecated in favour of `ConversationMetadataReportViewType`; it will be removed in 3.0.
- **[deprecation notice]** `ConversationChannel` is deprecated in favour of `ConversationChannelType`; it will be removed in 3.0.
- **[deprecation notice]** `ChannelIdentity` moved to `sinch.domains.conversation.models.v1.shared`; the old `messages.shared` import path is a re-export and will be removed in 3.0.

### Voice

- **[feature]** New Voice domain, exposing the [Voice API v2](https://developers.sinch.com/docs/voice-2.0) under (`sinch_client.voice.v2`).
- **[feature]** Voice V2 Calls API: `start`, `list`, `get`, `interact_by_call_id`, and `interact_by_call_name` operations to create an outbound call, list calls, retrieve call details, and interact with an ongoing call by call ID or by session and call name.
- **[feature]** Voice V2 Batches API: `start`, `get`, `get_details`, and `stop` operations to create, retrieve, inspect, and stop batches of outbound calls.
- **[feature]** Voice V2 Sessions API: `get` operation to retrieve a session.
- **[feature]** Voice V2 Services API: `list`, `create`, `get`, `update`, and `delete` operations to manage services.
- **[feature]** Voice V2 Svaml API: `validate` and `describe` operations to validate and describe a SVAML payload.


---

## v2.1.0 – 2026-06-30

### SDK

- **[feature]** OAuth token requests are now automatically retried (up to 3 times, with exponential backoff and jitter) when the authentication service is rate-limited (`HTTP 429`). 
- **[dependency]** Set up minimum version for `requests` to `>=2.0.0` to prevent pulling in versions with known vulnerabilities.
- **[fix]** Fixed a race condition in OAuth token creation and renewal under concurrent requests: `TokenManagerBase` now uses a lock with double-checked locking so the initial token is fetched exactly once, and a new `refresh_auth_token(used_token)` deduplicates concurrent renewals by only fetching when the stale token still matches the cached one.
- **[refactor]** `HTTPTransport` now prepares and authenticates requests in `request()`, so the new `send_request(request_data)` receives an already-prepared `HttpRequest` and acts as a pure I/O primitive, simplifying subclassing.
- **[deprecation notice]** `HTTPTransport.send(endpoint)` is deprecated in favour of `send_request(request_data)`; the legacy method still works for backward compatibility, but will be removed in 3.0.
- **[deprecation notice]** `TokenManagerBase.invalidate_expired_token()` and `handle_invalid_token()` (and the `TokenState.EXPIRED` value) are deprecated and will be removed in 3.0, as token renewal now goes through `refresh_auth_token()`.
- **[tech]** Removed unused GitHub environment secrets from CI workflow and simplified test fixtures to use hardcoded test values.
- **[refactor]** Consolidated the duplicated per-domain `BaseModelConfiguration` classes into three shared base classes in `sinch.core.models.internal` (`BaseConfigModel`, `SnakeCaseExtrasModel`, `CamelCaseDumpModel`).
- **[doc]** Improve README structure and content.


### SMS

- **[feature]** SMS Groups API: `create`, `list`, `get`, `update`, `replace`, `delete`, and `list_members` operations, with full model, endpoint, and unit test coverage (see [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md#groups-api)).
- **[feature]** SMS Inbounds API: `get` and `list` operations, with full model, endpoint, and unit test coverage (see [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md#inbounds-api)).
- **[design]** SMS Sinch Events inbound payload models unified with the Inbounds API: `MOTextSinchEvent`, `MOBinarySinchEvent`, `MOMediaSinchEvent`, `MediaBody`, and `MediaItem` removed from `sinch_events`; use `InboundMessage` (and its variants) from `sinch.domains.sms.models.v1.types` instead (see [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md#sms-sinch-events)).


### Numbers

- **[feature]** `NumberSinchEvent` synchronized with the Numbers OAS spec: new `internal_failure_code` field, additional `status` values (`IN_REVIEW`, `BLOCKED`, `COMPLETED`, `REJECTED`, `EXPIRED`), a new `NUMBER_ORDER_PROCESSING` event type, and corrected event type `DEPROVISIONING_FROM_VOICE_PLATFORM` (previously `DEPROVISIONING_TO_VOICE_PLATFORM`).

---

## v2.0.1 – 2026-06-02

### SMS

- **[fix]** SMS paginator fix.

---

## v2.0.0 – 2026-03-31

### Breaking Changes

- see [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md#200)

### SDK

- **[design]** Requires explicit `sms_region` and `conversation_region` on `SinchClient` before using SMS and Conversation APIs (no silent US/EU defaults); runtime failure if unset.
- **[design]** The v1 asynchronous client and httpx-based async stack were removed; only synchronous `SinchClient` is supported.
- **[feature]** Automatic pagination via a shared `Paginator` pattern for paged list APIs.
- **[doc]** README and configuration tests clarify which credentials apply to each API.

### Conversation

- **[feature]** Messages API refresh: convenience send methods (`send_text_message()`, `send_card_message()`, `send_carousel_message()`, `send_choice_message()`, `send_contact_info_message()`, `send_list_message()`, `send_location_message()`, `send_media_message()`, `send_template_message()`), `list()` as a paginator, `update()`, `event_destination_target` (wires `callback_url`), and a `sinch_client.conversation.sinch_events(...)` helper for inbound event handling.
- **[feature]** Conversation Sinch Events (webhooks) support.
- **[design]** Conversation webhook REST client removed; handle inbound traffic via Sinch Events (see [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)).

### Numbers

- **[feature]** Flatter API (`rent`, `list`, `event_destinations`, and related entry points), `event_destination_target`, and a Numbers Sinch Events helper.
- **[feature]** Available Regions endpoint.
- **[feature]** Webhook helper validates the signing secret in `validate_signature_header()`.
- **[tech]** Numbers Events payloads are passed through without client-side pre-processing.

### Number Lookup

- **[feature]** Number Lookup v2 (lookup API, models, snippets, and E2E coverage).

### SMS

- **[design]** SMS client configuration and authentication paths refactored for project vs service-plan credentials, including delivery-report flows.
- **[feature]** SMS delivery reports models and pagination. `groups` and `inbounds` are planned for a future release (see migration guide).
- **[feature]** SMS Sinch Events (webhooks) support.
- **[doc]** SMS migration guide and Sinch events quickstart material.

### Verification

- **[design]** Verification V1 APIs are removed. V2 Verification support is planned in a future release (see [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)).

### Voice

- **[design]** Voice V1 APIs are removed. V2 Voice support is planned in a future release (see [MIGRATION_GUIDE.md](MIGRATION_GUIDE.md)).

### Others

- **[dependency]** Pydantic v2 (`pydantic = ">=2.0.0"`).
- **[releasing]** Ruff linter adoption and CI workflow updates.
- **[doc]** Snippets and Getting Started live under `examples/`.
- **[doc]** Docstring updates across Numbers, SMS, and Conversation.
- **[refactor]** Model, type, and class renames.
- **[tech]** Conversation, Numbers, and SMS models and endpoints resynchronized with OpenAPI specification.
- **[test]** E2E test infrastructure and refactoring; SMS batches test coverage.

---

## v1.1.4 – 2025-10-23

### SDK

- **[feature]** Python 3.13 and 3.14 support.
- **[releasing]** CI updates.

---

## v1.1.3 – 2025-09-11

### Voice

- **[fix]** DTMF conference fix.

---

## v1.1.2 – 2025-06-18

### Test

- **[test]** End-to-end tests disabled.
- **[test]** Tests and CI improvements.

### SDK

- **[fix]** Async authentication fixes.

### Chore

- **[doc]** README link updates.
- **[releasing]** CI and release-related updates.

---

## v1.1.1 – 2024-12-19

### SDK

- **[fix]** Remove aiohttp leftovers.

---

## v1.1.0 – 2024-12-19

### Chore

- **[releasing]** CI strategy updates.

### Verification

- **[feature]** Backwards-compatible Verification API update.

### SDK

- **[feature]** PyPI publishing and httpx/async HTTP stack.

### SMS

- **[feature]** SMS service plan API.

---

## v1.0.0 – 2024-05-20

### SDK

- **[feature]** Verification API.
- **[feature]** Voice API.

### Chore

- **[doc]** General availability README updates.
