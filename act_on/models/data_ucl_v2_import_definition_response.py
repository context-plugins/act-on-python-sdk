from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .mapping_data import MappingData, MappingDataDict


class DataUclV2ImportDefinitionResponse(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    import_definition_id: int = Field(default=0, alias="importDefinitionId")
    import_definition_name: Optional[str] = Field(default=UNSET, alias="importDefinitionName")
    merge_strategy: Optional[str] = Field(default=UNSET, alias="mergeStrategy")
    object_type: Optional[str] = Field(default=UNSET, alias="objectType")
    mappings: Optional[list[MappingData]] = UNSET
    import_segment_ids: Optional[Any] = Field(default=UNSET, alias="importSegmentIds")
    delimiter: Optional[str] = UNSET
    quote: Optional[str] = UNSET


class DataUclV2ImportDefinitionResponseDict(TypedDict):
    account_id: NotRequired[str]
    import_definition_id: NotRequired[int]
    import_definition_name: NotRequired[str]
    merge_strategy: NotRequired[str]
    object_type: NotRequired[str]
    mappings: NotRequired[list[MappingDataDict]]
    import_segment_ids: NotRequired[Any]
    delimiter: NotRequired[str]
    quote: NotRequired[str]
