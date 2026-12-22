from typing import Optional

from pydantic import Field, conlist

from sinch.domains.voice.models.v2.internal.base.base_model_configuration import (
    BaseModelConfiguration,
)


class MessageEvents(BaseModelConfiguration):
    on_finish: Optional[conlist("SvamlCommand")] = Field(
        default=None,
        alias="onFinish",
        description="Commands to execute when playback of the message sequence ends.\n\n`onFinish` is triggered once playback of the sequence has ended, whether all messages were played or playback was interrupted by a `stopMessages` command before the whole sequence was played.\n\nIf a `stopMessages` command cancels the sequence before its playback starts, the sequence is never played and `onFinish` is not triggered.",
    )
