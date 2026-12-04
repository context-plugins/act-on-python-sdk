from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2ImportDefinitionRequestUpdateAnImportDefinition(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Act-On account ID"""

    delimiter: str = "COMMA"
    """An optional attribute to specify CSV delimiter."""

    import_definition_id: Optional[int] = Field(default=UNSET, alias="importDefinitionId")
    """The id of the Import Definition"""

    import_definition_name: str = Field(alias="importDefinitionName")
    """The name of the Import Definition"""

    import_segment_ids: Optional[list[str]] = Field(default=UNSET, alias="importSegmentIds")
    """An optional list of segments for the imported records to join"""

    mappings: list[Any]
    """Field mappings for the import"""

    merge_strategy: str = Field(default="EMAIL", alias="mergeStrategy")
    """The merge strategy to use for the import"""

    object_type: Optional[str] = Field(default=UNSET, alias="objectType")
    """Required value for EXTERNAL_ID mergeStrategy"""

    quote: str = "QUOTE"
    """An optional attribute to specify CSV delimiter."""


class UclV2ImportDefinitionRequestUpdateAnImportDefinitionDict(TypedDict):
    account_id: str
    delimiter: NotRequired[str]
    import_definition_id: NotRequired[int]
    import_definition_name: str
    import_segment_ids: NotRequired[list[str]]
    mappings: list[Any]
    merge_strategy: str
    object_type: NotRequired[str]
    quote: NotRequired[str]
