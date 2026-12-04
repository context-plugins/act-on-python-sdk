from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class Api1CustomeventsRequest(SdkBaseModel):
    destination: Optional[str] = UNSET
    """Specify a unique name for the custom event."""

    fieldseparator: Optional[str] = UNSET
    """Set field separator character ("TAB", "COMMA", "SEMICOLON", "SPACE" )"""

    quotecharacter: Optional[str] = UNSET
    """Set field quote character ("NONE", "SINGLE_QUOTE", "DOUBLE_QUOTE")"""

    firstrow: Optional[str] = UNSET
    """Does the first row of the source data contain a heading? ("Y","N")"""

    customeventaction: Optional[str] = UNSET
    """Set the event type of the custom event. ("CUSTOM_DOWNLOADED", "CUSTOM_REGISTERED", "CUSTOM_ATTENDED",
    "CUSTOM_GENERAL", "CUSTOM_GENERAL1", "CUSTOM_GENERAL2", "CUSTOM_GENERAL3", "CUSTOM_GENERAL4", "CUSTOM_GENERAL5")"""

    emailcolidx: Optional[str] = UNSET
    """Column index (zero-based) for email in the source file."""

    datecolidx: Optional[str] = UNSET
    """Column index (zero-based) for the date for the custom event in the source file."""

    titlecolidx: Optional[str] = UNSET
    """Column index (zero-based) for the event title for the custom event in the source file."""

    dateformat: Optional[str] = UNSET
    """dateformat Examples: <p> SLASH FORMATS: MM/dd/yyyy (01/25/2023) dd/MM/yyyy (25/01/2023) MM/dd/yy (01/25/2023)
    dd/MM/yy (01/25/23) yyyy/MM/dd (2023/01/25) </p> <p>DASH FORMATS: MM-dd-yyyy (01-25-2023) dd-MM-yyyy (25-01-2023)
    MM-dd-yy (01-25-2023) dd-MM-yy (01-25-23) yyyy-MM-dd (2023-01-25) </p> <p> TEXTUAL MONTH: dd MMM yyyy (25 Jan 2032)
    MMM dd yyyy (Jan 25 2023) dd MMMM yyyy (25 Jaunuary 2023) EEE, dd MMM yyyy (Tue, 25 Jan 2023) EEEE, dd MMMM yyyy
    (Tuesday, 25 January 2023) </p>"""

    filename: Optional[str] = UNSET
    notecolidx: Optional[str] = UNSET
    """Column index (zero-based) for an optional note from the source file."""

    titlecount: Optional[str] = UNSET
    """Set the number of new titles you expect to add from the source file. There's no need to count existing titles
    already within the custom touch event"""

    file: Optional[FileResponse] = Field(default=UNSET, alias="File")


class Api1CustomeventsRequestDict(TypedDict):
    destination: NotRequired[str]
    fieldseparator: NotRequired[str]
    quotecharacter: NotRequired[str]
    firstrow: NotRequired[str]
    customeventaction: NotRequired[str]
    emailcolidx: NotRequired[str]
    datecolidx: NotRequired[str]
    titlecolidx: NotRequired[str]
    dateformat: NotRequired[str]
    filename: NotRequired[str]
    notecolidx: NotRequired[str]
    titlecount: NotRequired[str]
    file: NotRequired[FileResponse]
