from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Data(SdkBaseModel):
    account_id: Optional[str] = Field(default=UNSET, alias="accountId")
    import_id: Optional[str] = Field(default=UNSET, alias="importId")
    import_definition_id: int = Field(default=0, alias="importDefinitionId")
    import_status: Optional[str] = Field(default=UNSET, alias="importStatus")
    error_message: Optional[Any] = Field(default=UNSET, alias="errorMessage")
    submitted_count: int = Field(default=0, alias="submittedCount")
    unsubmitted_count: int = Field(default=0, alias="unsubmittedCount")
    created_count: int = Field(default=0, alias="createdCount")
    updated_count: int = Field(default=0, alias="updatedCount")
    failed_count: int = Field(default=0, alias="failedCount")
    rejected_count: int = Field(default=0, alias="rejectedCount")


class DataDict(TypedDict):
    account_id: NotRequired[str]
    import_id: NotRequired[str]
    import_definition_id: NotRequired[int]
    import_status: NotRequired[str]
    error_message: NotRequired[Any]
    submitted_count: NotRequired[int]
    unsubmitted_count: NotRequired[int]
    created_count: NotRequired[int]
    updated_count: NotRequired[int]
    failed_count: NotRequired[int]
    rejected_count: NotRequired[int]
