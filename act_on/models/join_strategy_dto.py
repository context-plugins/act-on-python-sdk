from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.base_selector import BaseSelectorOrStr
from .enums.duplicates import DuplicatesOrStr
from .enums.other_selector import OtherSelectorOrStr


class JoinStrategyDto(SdkBaseModel):
    """Configuration for join operations between Act-On Contacts and Custom Objects"""

    use_defaults: Optional[bool] = Field(default=UNSET, alias="useDefaults")
    """When set to true, other parameters are ignored and the defaults are used based on the relationship type of the
    custom object. Defaults to false"""

    join_enabled: Optional[bool] = Field(default=UNSET, alias="joinEnabled")
    """Enable or disable join with other data. Defaults to true"""

    only_matching: Optional[bool] = Field(default=UNSET, alias="onlyMatching")
    """If true, only matching records will be joined. Defaults to false"""

    duplicates: Optional[DuplicatesOrStr] = UNSET
    """Strategy for handling duplicates. If not provided, defaults to 'noJoinFieldsDuplicates for Custom Objects with
    'one-to-one' relationship and 'noActOnContactsJoinFieldsDuplicates' for 'one-to-many' relationship"""

    other_order_by_field: Optional[str] = Field(default=UNSET, alias="otherOrderByField")
    """Field name to order joined data by. If not provided, defaults to 'updatedDate'"""

    other_selector: Optional[OtherSelectorOrStr] = Field(default=UNSET, alias="otherSelector")
    """Selection strategy for joined data when duplicates exist. If not provided, defaults to 'last'"""

    base_order_by_field: Optional[str] = Field(default=UNSET, alias="baseOrderByField")
    """Field name to order base data by. If not provided, defaults to 'sys.createdAt'"""

    base_selector: Optional[BaseSelectorOrStr] = Field(default=UNSET, alias="baseSelector")
    """Selection strategy for the base data when duplicates exist. If not provided, defaults to 'last'"""


class JoinStrategyDtoDict(TypedDict):
    use_defaults: NotRequired[bool]
    join_enabled: NotRequired[bool]
    only_matching: NotRequired[bool]
    duplicates: NotRequired[DuplicatesOrStr]
    other_order_by_field: NotRequired[str]
    other_selector: NotRequired[OtherSelectorOrStr]
    base_order_by_field: NotRequired[str]
    base_selector: NotRequired[BaseSelectorOrStr]
