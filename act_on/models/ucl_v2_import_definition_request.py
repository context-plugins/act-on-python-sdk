from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.delimiter import Delimiter, DelimiterOrStr
from .enums.merge_strategy import MergeStrategy, MergeStrategyOrStr
from .enums.quote import Quote, QuoteOrStr
from .mapping_model import MappingModel, MappingModelDict


class UclV2ImportDefinitionRequest(SdkBaseModel):
    account_id: str = Field(alias="accountId")
    """The Act-On account ID"""

    delimiter: DelimiterOrStr = Delimiter.COMMA
    """An optional attribute to specify CSV delimiter (acknowledging that if you use something other than a comma, the
    file is no longer a CSV...)"""

    import_definition_name: str = Field(alias="importDefinitionName")
    """The name of the Import Definition"""

    import_segment_ids: Optional[list[str]] = Field(default=UNSET, alias="importSegmentIds")
    """An optional list of segments for the imported records to join"""

    mappings: list[MappingModel]
    """Field mappings for the import"""

    merge_strategy: MergeStrategyOrStr = Field(default=MergeStrategy.EMAIL, alias="mergeStrategy")
    """The merge strategy to use for the import"""

    object_type: Optional[str] = Field(default=UNSET, alias="objectType")
    """Required value for EXTERNAL_ID mergeStrategy"""

    quote: QuoteOrStr = Quote.QUOTE
    """An optional attribute to specify how text strings are identified. (QUOTE is for "double quote". SIMPLE_QUOTE is a
    'single quote'.)"""


class UclV2ImportDefinitionRequestDict(TypedDict):
    account_id: str
    delimiter: NotRequired[DelimiterOrStr]
    import_definition_name: str
    import_segment_ids: NotRequired[list[str]]
    mappings: list[MappingModelDict]
    merge_strategy: MergeStrategyOrStr
    object_type: NotRequired[str]
    quote: NotRequired[QuoteOrStr]
