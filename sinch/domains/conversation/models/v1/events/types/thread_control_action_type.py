from typing import Literal, Union

from pydantic import StrictStr


ThreadControlActionType = Union[
    Literal[
        "THREAD_CONTROL_ACTION_PASS",
        "THREAD_CONTROL_ACTION_TAKE",
        "THREAD_CONTROL_ACTION_RELEASE",
    ],
    StrictStr,
]
