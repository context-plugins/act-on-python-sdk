from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .field_definition_dto import FieldDefinitionDto, FieldDefinitionDtoDict
from .relationship_definition_dto import RelationshipDefinitionDto, RelationshipDefinitionDtoDict


class CreateSchemaRequestDto(SdkBaseModel):
    """The schema creation details"""

    name: Optional[str] = UNSET
    """Name of the custom object"""

    description: Optional[str] = UNSET
    """Description of the custom object"""

    data_type: Optional[str] = Field(default=UNSET, alias="dataType")
    """Data type of the custom object"""

    fields: Optional[list[FieldDefinitionDto]] = UNSET
    """List of fields in the custom object"""

    required_fields: Optional[list[str]] = Field(default=UNSET, alias="requiredFields")
    """List of required fields in the custom object"""

    unique_field_set: Optional[list[str]] = Field(default=UNSET, alias="uniqueFieldSet")
    """List of unique fields in the custom object"""

    event_timestamp_field: Optional[str] = Field(default=UNSET, alias="eventTimestampField")
    """Field name that contains the event timestamp"""

    primary_email_field: Optional[str] = Field(default=UNSET, alias="primaryEmailField")
    """Field name that contains the primary email"""

    external_id_field: Optional[str] = Field(default=UNSET, alias="externalIdField")
    """Field name that contains the external id"""

    object_type_field: Optional[str] = Field(default=UNSET, alias="objectTypeField")
    """Field name that contains the object type"""

    relationships: Optional[list[RelationshipDefinitionDto]] = UNSET
    """List of relationships of the custom object"""


class CreateSchemaRequestDtoDict(TypedDict):
    name: NotRequired[str]
    description: NotRequired[str]
    data_type: NotRequired[str]
    fields: NotRequired[list[FieldDefinitionDtoDict]]
    required_fields: NotRequired[list[str]]
    unique_field_set: NotRequired[list[str]]
    event_timestamp_field: NotRequired[str]
    primary_email_field: NotRequired[str]
    external_id_field: NotRequired[str]
    object_type_field: NotRequired[str]
    relationships: NotRequired[list[RelationshipDefinitionDtoDict]]
