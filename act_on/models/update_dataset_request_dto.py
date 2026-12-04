from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UpdateDatasetRequestDto(SdkBaseModel):
    """The dataset update details"""

    name: Optional[str] = UNSET
    """Name of the dataset"""

    description: Optional[str] = UNSET
    """Description of the dataset"""

    is_default: Optional[bool] = Field(default=UNSET, alias="isDefault")
    """Whether to set the dataset as the default for the custom object"""


class UpdateDatasetRequestDtoDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    is_default: NotRequired[bool]
