from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1LogoResponseGetALogo(SdkBaseModel):
    url_str: Optional[str] = UNSET
    url_str_ts: Optional[str] = UNSET
    alt_txt: Optional[str] = UNSET
    tool_tip: Optional[str] = UNSET
    target_url: Optional[str] = UNSET
    id: Optional[str] = UNSET
    title: Optional[str] = UNSET


class Api1LogoResponseGetALogoDict(TypedDict):
    url_str: NotRequired[str]
    url_str_ts: NotRequired[str]
    alt_txt: NotRequired[str]
    tool_tip: NotRequired[str]
    target_url: NotRequired[str]
    id: NotRequired[str]
    title: NotRequired[str]
