from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1ListRequest(SdkBaseModel):
    listname: Optional[str] = UNSET
    """Specify list name"""

    uploadspecs: Optional[str] = UNSET
    """A JSON formatted object to describe the structure of the list that is being created."""

    file: Optional[FileResponse] = UNSET
    quotecharacter: Optional[str] = UNSET
    """Set field quote character.<p> ("NONE", "SINGLE_QUOTE", "DOUBLE_QUOTE")</p>"""

    fieldseparator: Optional[str] = UNSET
    """Set field separator character.<p> ("COMMA", "SEMICOLON" )</p>"""

    headings: Optional[str] = UNSET
    """Does the first row of the source data contain a heading?<p> ("Y","N")</p>"""

    foldername: Optional[str] = UNSET
    """Specify the folder name to store the list. Lists are stored in the default folder by default."""


class Api1ListRequestDict(TypedDict):
    listname: NotRequired[str]
    uploadspecs: NotRequired[str]
    file: NotRequired[FileResponse]
    quotecharacter: NotRequired[str]
    fieldseparator: NotRequired[str]
    headings: NotRequired[str]
    foldername: NotRequired[str]
