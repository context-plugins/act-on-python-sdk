from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class FieldDefinitionDto(SdkBaseModel):
    """A custom object field definition"""

    id: Optional[str] = UNSET
    """ID of the field"""

    name: Optional[str] = UNSET
    """Name of the field"""

    type_: Optional[str] = Field(default=UNSET, alias="type")
    """Data type of the field"""

    description: Optional[str] = UNSET
    """Description of the field"""

    display_name: Optional[str] = Field(default=UNSET, alias="displayName")
    """Display name of the field"""

    properties: Optional[dict[str, str]] = UNSET
    """Field specific set of properties. Supported properties vary by field type: JSON: 'format' (json|base64) ENUM:
    'enumName' (string), 'enumValues' (string), 'enumValuesCaseSensitive' (true|false) STRING_ARRAY: 'CSVSeparator'
    (comma, semicolon, pipe, or tab) DATE: 'format' (date format pattern), 'formatHint' (hint string) DATETIME: 'format'
    (datetime format pattern), 'formatHint' (hint string), 'timezone' (timezone identifier) CURRENCY: 'currencyCode'
    (ISO currency code like USD, EUR, etc.)"""

    extra_data: Optional[str] = Field(default=UNSET, alias="extraData")
    """Extra data"""


class FieldDefinitionDtoDict(TypedDict):
    id: NotRequired[str]
    name: NotRequired[str]
    type_: NotRequired[str]
    description: NotRequired[str]
    display_name: NotRequired[str]
    properties: NotRequired[dict[str, str]]
    extra_data: NotRequired[str]
