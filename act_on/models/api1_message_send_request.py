from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MessageSendRequest(SdkBaseModel):
    title: Optional[str] = UNSET
    """Specify Message Title"""

    iscustom: Optional[str] = UNSET
    """Is this a custom message? ("Y","N")"""

    senderemail: Optional[str] = UNSET
    """Specify the verified sender email address."""

    sendername: Optional[str] = UNSET
    """Specify the verified sender name."""

    istextonly: Optional[str] = UNSET
    """Are you sending a text-only message? ("Y","N")"""

    istransactional: Optional[str] = UNSET
    """Are you sending a transactional message? ("Y","N")"""

    issuppressduplicates: Optional[str] = UNSET
    """Do you want to suppress duplicates? ("Y","N")"""

    sendtoids: Optional[str] = UNSET
    """Specify the list IDs if you are sending complete lists. (Comma-Separated)"""

    suppressids: Optional[str] = UNSET
    """Specify the list IDs of lists you would like to suppress against this send. (Comma-Separated)"""

    sendtorecids: Optional[str] = UNSET
    """Specify the record IDs if you are sending to specific records. (Comma-Separated)"""

    when: Optional[str] = UNSET
    """Specify when the message should be sent. ("UNIX epoch timestamp")"""

    subject: Optional[str] = UNSET
    """If custom, specify a subject for the message."""

    htmlbody: Optional[str] = UNSET
    """If custom, specify the HTML for the message."""

    textbody: Optional[str] = UNSET
    """If custom, specify the TEXT body for the message."""

    headerid: Optional[str] = UNSET
    """If custom, specify the header ID for the message."""

    footerid: Optional[str] = UNSET
    """If custom, specify the footer ID for the message."""

    categoryid: Optional[str] = UNSET
    """Specify the category ID of the subscription category to use for the message."""

    logoid: Optional[str] = UNSET
    """If custom, specify the logo ID for the message."""

    whenend: Optional[str] = UNSET
    """If sending over time specify the time when you want the message end. ("UNIX epoch timestamp")"""

    timezone: Optional[str] = UNSET
    """If sending in the recipients time set the fallback timezone if no timezone is present."""

    createcrmmsgsentnotes: Optional[str] = UNSET
    """If sending to a CRM list do you want to send a CRM note? ("true","false")"""

    replytoemail: Optional[str] = UNSET
    """Specify the verified reply-to email address"""

    replytoname: Optional[str] = UNSET
    """Specify the verified reply-to name"""


class Api1MessageSendRequestDict(TypedDict):
    title: NotRequired[str]
    iscustom: NotRequired[str]
    senderemail: NotRequired[str]
    sendername: NotRequired[str]
    istextonly: NotRequired[str]
    istransactional: NotRequired[str]
    issuppressduplicates: NotRequired[str]
    sendtoids: NotRequired[str]
    suppressids: NotRequired[str]
    sendtorecids: NotRequired[str]
    when: NotRequired[str]
    subject: NotRequired[str]
    htmlbody: NotRequired[str]
    textbody: NotRequired[str]
    headerid: NotRequired[str]
    footerid: NotRequired[str]
    categoryid: NotRequired[str]
    logoid: NotRequired[str]
    whenend: NotRequired[str]
    timezone: NotRequired[str]
    createcrmmsgsentnotes: NotRequired[str]
    replytoemail: NotRequired[str]
    replytoname: NotRequired[str]
