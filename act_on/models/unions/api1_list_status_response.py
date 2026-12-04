from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..job_pending import JobPending, JobPendingDict
from ..job_running import JobRunning, JobRunningDict
from ..successful_response import SuccessfulResponse, SuccessfulResponseDict

Api1ListStatusResponse: TypeAlias = Annotated[
    SuccessfulResponse | JobRunning | JobPending | Unknown, Field(union_mode="left_to_right")
]

Api1ListStatusResponseDict: TypeAlias = SuccessfulResponseDict | JobRunningDict | JobPendingDict
