from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2ContactByFieldsRequest(SdkBaseModel):
    body: Optional[str] = Field(default=UNSET, alias="Body")
    """The body should be an array of strings listing the names of the fields to be returned: ["e-mail address","first
    name"]"""


class UclV2ContactByFieldsRequestDict(TypedDict):
    body: NotRequired[str]
