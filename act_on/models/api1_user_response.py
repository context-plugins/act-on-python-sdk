from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1UserResponse(SdkBaseModel):
    email: Optional[str] = UNSET
    status: Optional[str] = UNSET
    privilege_responses: Optional[list[Any]] = Field(default=UNSET, alias="privilegeResponses")


class Api1UserResponseDict(TypedDict):
    email: NotRequired[str]
    status: NotRequired[str]
    privilege_responses: NotRequired[list[Any]]
