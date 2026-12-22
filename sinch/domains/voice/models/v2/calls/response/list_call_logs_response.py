from pydantic import Field, conlist

from sinch.domains.voice.models.v2.calls.shared.call_log_entry import (
    CallLogEntry,
)
from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class ListCallLogsResponse(BaseModelConfiguration):
    logs: conlist(CallLogEntry) = Field(
        default=...,
        description="Call log entries, oldest first. Each entry matches the schema selected by its `code`.",
    )
