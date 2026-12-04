from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .data_ucl_v2_import_definition_response import (
    DataUclV2ImportDefinitionResponse,
    DataUclV2ImportDefinitionResponseDict,
)


class UclV2ImportDefinitionResponse(SdkBaseModel):
    data: Optional[DataUclV2ImportDefinitionResponse] = UNSET


class UclV2ImportDefinitionResponseDict(TypedDict):
    data: NotRequired[DataUclV2ImportDefinitionResponseDict]
