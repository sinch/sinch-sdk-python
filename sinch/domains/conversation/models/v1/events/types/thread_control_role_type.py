from typing import Literal, Union

from pydantic import StrictStr


ThreadControlRoleType = Union[
    Literal[
        "THREAD_CONTROL_ROLE_AI_AGENT",
        "THREAD_CONTROL_ROLE_CTWA",
        "THREAD_CONTROL_ROLE_CUSTOMER_SERVICE",
        "THREAD_CONTROL_ROLE_ESCALATION",
        "THREAD_CONTROL_ROLE_MARKETING",
        "THREAD_CONTROL_ROLE_UTILITY",
    ],
    StrictStr,
]
