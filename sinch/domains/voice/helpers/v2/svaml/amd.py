from collections.abc import Sequence
from typing import Union, cast

from sinch.core.models.internal.utils import strip_unset
from sinch.core.sentinel import UNSET, UnsetOr
from sinch.domains.voice.helpers.v2.svaml.internal.utils import as_commands
from sinch.domains.voice.models.v2.svaml.types import (
    AmdCommandDict,
    SvamlCommandDict,
)


class Amd:
    """Helpers to build the Answering Machine Detection SVAML commands."""

    @staticmethod
    def activate(
        *,
        on_human: UnsetOr[
            Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        ] = UNSET,
        on_machine: UnsetOr[
            Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        ] = UNSET,
        on_beep: UnsetOr[
            Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        ] = UNSET,
        on_no_beep: UnsetOr[
            Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        ] = UNSET,
        on_unknown: UnsetOr[
            Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        ] = UNSET,
        on_failure: UnsetOr[
            Union[SvamlCommandDict, Sequence[SvamlCommandDict]]
        ] = UNSET,
    ) -> AmdCommandDict:
        """
        AMD (Answering Machine Detection) command to detect what answered the
        call. Possible outcomes are: human, machine, beep, no beep, unknown,
        or a failure of the detection.

        This is a non-blocking command — the next command in the sequence
        executes immediately while detection runs in parallel. Results are
        delivered via events, which defines different call
        flows depending on whether a human, machine, beep, or unknown entity
        answers the call, whether a machine answered without a beep being
        detected, or whether the detection failed.

        :param on_human: SVAML commands to be executed when a human is
            detected.
        :type on_human: UnsetOr[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        :param on_machine: SVAML commands to be executed when a machine is
            detected.
        :type on_machine: UnsetOr[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        :param on_beep: SVAML commands to be executed when a beep is detected.
        :type on_beep: UnsetOr[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        :param on_no_beep: SVAML commands to be executed when a machine is
            detected, but no beep is detected. This event follows
            ``on_machine`` and is mutually exclusive with ``on_beep``.
        :type on_no_beep: UnsetOr[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        :param on_unknown: SVAML commands to be executed when an unknown event
            is detected.
        :type on_unknown: UnsetOr[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        :param on_failure: SVAML commands to be executed when the answering
            machine detection fails.
        :type on_failure: UnsetOr[Union[SvamlCommandDict, Sequence[SvamlCommandDict]]]
        :returns: The ``amd`` command.
        :rtype: AmdCommandDict
        """
        events = strip_unset(
            {
                "on_human": as_commands(on_human),
                "on_machine": as_commands(on_machine),
                "on_beep": as_commands(on_beep),
                "on_no_beep": as_commands(on_no_beep),
                "on_unknown": as_commands(on_unknown),
                "on_failure": as_commands(on_failure),
            }
        )
        return cast(
            AmdCommandDict,
            strip_unset(
                {"command": "amd", "events": events if events else UNSET}
            ),
        )
