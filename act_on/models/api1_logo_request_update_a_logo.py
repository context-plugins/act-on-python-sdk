from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1LogoRequestUpdateALogo(SdkBaseModel):
    name: Optional[str] = UNSET
    """Specify a name for the image."""

    alttext: Optional[str] = UNSET
    """Specify the alternative text for the image."""

    tooltip: Optional[str] = UNSET
    """Specify the text to display when hovering over the image."""

    targeturl: Optional[str] = UNSET
    """Specify the target URL for the image."""


class Api1LogoRequestUpdateALogoDict(TypedDict):
    name: NotRequired[str]
    alttext: NotRequired[str]
    tooltip: NotRequired[str]
    targeturl: NotRequired[str]
