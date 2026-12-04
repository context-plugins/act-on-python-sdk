from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, FileResponse, Optional, SdkBaseModel


class UclV2ImportContactsRequest(SdkBaseModel):
    file: Optional[FileResponse] = UNSET
    """CSV with contact data matching the provided import definition. Limit of 200MB."""


class UclV2ImportContactsRequestDict(TypedDict):
    file: NotRequired[FileResponse]
