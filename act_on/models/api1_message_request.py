from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MessageRequest(SdkBaseModel):
    type_: Optional[str] = Field(default=UNSET, alias="type")
    """draft or template"""

    subject: Optional[str] = UNSET
    """Specify a subject for the message."""

    title: Optional[str] = UNSET
    """Specify the title of the message."""

    htmlbody: Optional[str] = UNSET
    """Specify the HTML for the message."""

    textbody: Optional[str] = UNSET
    """Specify the TEXT body for the message."""

    foldername: Optional[str] = UNSET
    """Specify the folder name to store the message."""

    sendername: Optional[str] = UNSET
    """Specify the verified sender name."""

    senderemail: Optional[str] = UNSET
    """Specify the verified sender email address"""

    headerid: Optional[str] = UNSET
    """Specify the header ID for the message."""

    footerid: Optional[str] = UNSET
    """Specify the footer ID for the message."""

    logoid: Optional[str] = UNSET
    """Specify the logo ID for the message."""

    isnewcomposer: Optional[bool] = UNSET
    """Specifies whether the template should be created with new or legacy composer"""


class Api1MessageRequestDict(TypedDict):
    type_: NotRequired[str]
    subject: NotRequired[str]
    title: NotRequired[str]
    htmlbody: NotRequired[str]
    textbody: NotRequired[str]
    foldername: NotRequired[str]
    sendername: NotRequired[str]
    senderemail: NotRequired[str]
    headerid: NotRequired[str]
    footerid: NotRequired[str]
    logoid: NotRequired[str]
    isnewcomposer: NotRequired[bool]
