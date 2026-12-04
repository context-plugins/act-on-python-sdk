from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Api1MessageReportResponse(SdkBaseModel):
    status: Optional[str] = UNSET
    sent: int = 0
    delivered: int = 0
    bounced: int = 0
    hard_bounced: int = Field(default=0, alias="hardBounced")
    soft_bounced: int = Field(default=0, alias="softBounced")
    opened: Optional[list[int]] = UNSET
    effectiveopened: Optional[list[int]] = UNSET
    clicked: Optional[list[int]] = UNSET
    notsent: Optional[list[int]] = UNSET
    notopened: int = 0
    optout: int = 0
    spam: int = 0
    last_open: Optional[str] = Field(default=UNSET, alias="lastOpen")
    last_click: Optional[str] = Field(default=UNSET, alias="lastClick")
    last_open_ts: int = Field(default=0, alias="lastOpenTS")
    last_click_ts: int = Field(default=0, alias="lastClickTS")
    rebroadcast: int = 0
    rebroadcast_click: int = Field(default=0, alias="rebroadcastClick")
    msg_id: Optional[str] = Field(default=UNSET, alias="msgId")
    subject: Optional[str] = UNSET
    title: Optional[str] = UNSET
    sentto: Optional[list[str]] = UNSET
    suppressedon: Optional[list[Any]] = UNSET


class Api1MessageReportResponseDict(TypedDict):
    status: NotRequired[str]
    sent: NotRequired[int]
    delivered: NotRequired[int]
    bounced: NotRequired[int]
    hard_bounced: NotRequired[int]
    soft_bounced: NotRequired[int]
    opened: NotRequired[list[int]]
    effectiveopened: NotRequired[list[int]]
    clicked: NotRequired[list[int]]
    notsent: NotRequired[list[int]]
    notopened: NotRequired[int]
    optout: NotRequired[int]
    spam: NotRequired[int]
    last_open: NotRequired[str]
    last_click: NotRequired[str]
    last_open_ts: NotRequired[int]
    last_click_ts: NotRequired[int]
    rebroadcast: NotRequired[int]
    rebroadcast_click: NotRequired[int]
    msg_id: NotRequired[str]
    subject: NotRequired[str]
    title: NotRequired[str]
    sentto: NotRequired[list[str]]
    suppressedon: NotRequired[list[Any]]
