from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1SubscriptionOptoutRequest(SdkBaseModel):
    email: Optional[str] = UNSET
    """Specify the email address"""

    category: Optional[str] = UNSET
    """Specify the category name"""

    action: Optional[str] = UNSET
    """Specify recorded subscription status. <p>("optin", "optout")</p>"""


class Api1SubscriptionOptoutRequestDict(TypedDict):
    email: NotRequired[str]
    category: NotRequired[str]
    action: NotRequired[str]
