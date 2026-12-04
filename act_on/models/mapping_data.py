from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class MappingData(SdkBaseModel):
    csv_column: Optional[str] = Field(default=UNSET, alias="csvColumn")
    acton_column: Optional[str] = Field(default=UNSET, alias="actonColumn")
    overwrite_existing_value: bool = Field(default=True, alias="overwriteExistingValue")
    data_format: Optional[Any] = Field(default=UNSET, alias="dataFormat")


class MappingDataDict(TypedDict):
    csv_column: NotRequired[str]
    acton_column: NotRequired[str]
    overwrite_existing_value: NotRequired[bool]
    data_format: NotRequired[Any]
