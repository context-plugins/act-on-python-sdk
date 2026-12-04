from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Msgresult(SdkBaseModel):
    name: Optional[str] = UNSET
    msg_id: Optional[str] = Field(default=UNSET, alias="msgId")
    msg_type: Optional[str] = Field(default=UNSET, alias="msgType")
    time_stamp: Optional[str] = Field(default=UNSET, alias="timeStamp")
    time_when: Optional[str] = Field(default=UNSET, alias="timeWhen")
    sender_name: Optional[str] = Field(default=UNSET, alias="senderName")
    sender_id: Optional[str] = Field(default=UNSET, alias="senderId")
    is_text_only: Optional[str] = Field(default=UNSET, alias="isTextOnly")
    sender_email: Optional[str] = Field(default=UNSET, alias="senderEmail")


class MsgresultDict(TypedDict):
    name: NotRequired[str]
    msg_id: NotRequired[str]
    msg_type: NotRequired[str]
    time_stamp: NotRequired[str]
    time_when: NotRequired[str]
    sender_name: NotRequired[str]
    sender_id: NotRequired[str]
    is_text_only: NotRequired[str]
    sender_email: NotRequired[str]
