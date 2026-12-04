from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TokenGrantTypePasswordResponse(SdkBaseModel):
    access_token: Optional[str] = UNSET
    refresh_token: Optional[str] = UNSET
    scope: Optional[str] = UNSET
    token_type: Optional[str] = UNSET
    expires_in: int = 0


class TokenGrantTypePasswordResponseDict(TypedDict):
    access_token: NotRequired[str]
    refresh_token: NotRequired[str]
    scope: NotRequired[str]
    token_type: NotRequired[str]
    expires_in: NotRequired[int]
