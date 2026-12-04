from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1ListResponseUpdateOrMergeAList(SdkBaseModel):
    status: Optional[str] = UNSET
    message: Optional[str] = UNSET
    job_id: Optional[str] = Field(default=UNSET, alias="jobId")


class Api1ListResponseUpdateOrMergeAListDict(TypedDict):
    status: NotRequired[str]
    message: NotRequired[str]
    job_id: NotRequired[str]
