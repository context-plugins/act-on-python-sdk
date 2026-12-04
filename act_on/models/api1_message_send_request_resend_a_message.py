from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MessageSendRequestResendAMessage(SdkBaseModel):
    sendtoids: Optional[str] = UNSET
    """Specify the list IDs if you are sending complete lists. (Comma-Separated)"""

    issuppressduplicates: Optional[str] = UNSET
    """Do you want to suppress duplicates? ("Y","N")"""

    suppressids: Optional[str] = UNSET
    """Specify the list IDs of lists you would like to suppress against this send. (Comma-Separated)"""

    sendtorecids: Optional[str] = UNSET
    """Specify the record IDs if you are sending to specific records. (Comma-Separated)"""

    when: Optional[str] = UNSET
    """Specify when the message should be sent. ("UNIX epoch timestamp")"""


class Api1MessageSendRequestResendAMessageDict(TypedDict):
    sendtoids: NotRequired[str]
    issuppressduplicates: NotRequired[str]
    suppressids: NotRequired[str]
    sendtorecids: NotRequired[str]
    when: NotRequired[str]
