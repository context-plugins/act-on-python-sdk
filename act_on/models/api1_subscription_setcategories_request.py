from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1SubscriptionSetcategoriesRequest(SdkBaseModel):
    email: Optional[str] = UNSET
    """Specify the email address"""

    category: Optional[str] = UNSET
    """Specify the second category name"""


class Api1SubscriptionSetcategoriesRequestDict(TypedDict):
    email: NotRequired[str]
    category: NotRequired[str]
