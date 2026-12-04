from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MessageRequestUpdateTemplateOrDraftMessage(SdkBaseModel):
    subject: Optional[str] = UNSET
    """Specify a subject for the message."""

    title: Optional[str] = UNSET
    """Specify the title of the message."""

    htmlbody: Optional[str] = UNSET
    """Specify the HTML for the message."""

    textbody: Optional[str] = UNSET
    """Specify the TEXT body for the message."""


class Api1MessageRequestUpdateTemplateOrDraftMessageDict(TypedDict):
    subject: NotRequired[str]
    title: NotRequired[str]
    htmlbody: NotRequired[str]
    textbody: NotRequired[str]
