from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MappingModel(SdkBaseModel):
    csv_column: Optional[str] = Field(default=UNSET, alias="csvColumn")
    """Header value in the source file"""

    acton_column: Optional[str] = Field(default=UNSET, alias="actonColumn")
    """Target field name in Act-On"""

    overwrite_existing_value: Optional[bool] = Field(default=UNSET, alias="overwriteExistingValue")
    """Should an existing value in Act-On be replaced, including with a NULL/Empty string from the source file."""

    data_format: Optional[str] = Field(default=UNSET, alias="dataFormat")
    """Leave blank or omit for most field types. Required for Date. Provide the format of the date such as "yyyy-MM-dd"
    (Follow LDML patterns.)"""


class MappingModelDict(TypedDict):
    csv_column: NotRequired[str]
    acton_column: NotRequired[str]
    overwrite_existing_value: NotRequired[bool]
    data_format: NotRequired[str]
