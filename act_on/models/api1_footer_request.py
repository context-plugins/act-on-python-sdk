from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1FooterRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Name of Footer"""

    html: Optional[str] = UNSET
    """Specify valid HTML for the footer."""

    text: Optional[str] = UNSET
    """Specify the text version of the footer."""


class Api1FooterRequestDict(TypedDict):
    title: NotRequired[str]
    html: NotRequired[str]
    text: NotRequired[str]
