from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.status import StatusOrStr


class HttpErrorResponseError(SdkBaseModel):
    error_id: Optional[str] = Field(default=UNSET, alias="errorId")
    request_uri: Optional[str] = Field(default=UNSET, alias="requestUri")
    error_message: Optional[str] = Field(default=UNSET, alias="errorMessage")
    error_list: Optional[list[str]] = Field(default=UNSET, alias="errorList")
    status: Optional[StatusOrStr] = UNSET


class HttpErrorResponseErrorDict(TypedDict):
    error_id: NotRequired[str]
    request_uri: NotRequired[str]
    error_message: NotRequired[str]
    error_list: NotRequired[list[str]]
    status: NotRequired[StatusOrStr]
