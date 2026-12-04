from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..new_custom_field import NewCustomField, NewCustomFieldDict
from ..new_standard_field import NewStandardField, NewStandardFieldDict

UclV2SchemaFieldResponse: TypeAlias = Annotated[
    NewStandardField | NewCustomField | Unknown, Field(union_mode="left_to_right")
]

UclV2SchemaFieldResponseDict: TypeAlias = NewStandardFieldDict | NewCustomFieldDict
