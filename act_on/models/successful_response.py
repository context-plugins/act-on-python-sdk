from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .details import Details, DetailsDict


class SuccessfulResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    job_details: Optional[str] = Field(default=UNSET, alias="jobDetails")
    details: Optional[Details] = UNSET


class SuccessfulResponseDict(TypedDict):
    status: NotRequired[str]
    job_details: NotRequired[str]
    details: NotRequired[DetailsDict]
