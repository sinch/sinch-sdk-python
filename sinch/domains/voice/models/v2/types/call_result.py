from typing import Literal, Union

from pydantic import StrictStr

CallResult = Union[
    Literal[
        "QUEUED",
        "INITIATED",
        "IN_PROGRESS",
        "COMPLETED",
        "REJECTED",
        "NOT_ANSWERED",
        "CANCELLED",
        "BUSY",
        "FAILED",
        "NO_ANSWER",
        "CANCEL",
    ],
    StrictStr,
]
"""
The result of a call.

.. deprecated:: 2.6.0
    ``NO_ANSWER`` and ``CANCEL`` are kept for compatibility only. The API now
    returns ``NOT_ANSWERED`` and ``CANCELLED`` instead. They will be removed
    in 3.0.
"""
