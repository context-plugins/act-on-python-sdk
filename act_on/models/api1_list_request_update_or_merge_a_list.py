from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1ListRequestUpdateOrMergeAList(SdkBaseModel):
    quotecharacter: Optional[str] = UNSET
    """Set field quote character ("NONE", "SINGLE_QUOTE", "DOUBLE_QUOTE")"""

    uploadspecs: Optional[str] = UNSET
    """A JSON formatted object to describe the structure of the list that is being uploaded."""

    mergespecs: Optional[str] = UNSET
    """A JSON formatted object to describe the structure of how the list is merged."""

    file: Optional[FileResponse] = UNSET
    headings: str = "Y"
    """Does the first row of the source data contain a heading? ("Y","N")"""

    fieldseparator: Optional[str] = UNSET
    """Set field separator character ("COMMA", "SEMICOLON" )"""

    put_empty_values: str = Field(default="N", alias="putEmptyValues")
    """Do you want values in the destination list to be overwritten by blanks if the source list is blank for the
    corresponding column? ("Y", "N")"""


class Api1ListRequestUpdateOrMergeAListDict(TypedDict):
    quotecharacter: NotRequired[str]
    uploadspecs: NotRequired[str]
    mergespecs: NotRequired[str]
    file: NotRequired[FileResponse]
    headings: NotRequired[str]
    fieldseparator: NotRequired[str]
    put_empty_values: NotRequired[str]
