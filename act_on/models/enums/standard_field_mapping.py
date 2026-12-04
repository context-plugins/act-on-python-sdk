from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StandardFieldMapping(str, Enum):
    """Include to select one of the standard contact fields"""

    EMAIL = "EMAIL"
    FIRST_NAME = "FIRST_NAME"
    MIDDLE_NAME = "MIDDLE_NAME"
    LAST_NAME = "LAST_NAME"
    COMPANY = "COMPANY"
    TITLE = "TITLE"
    DEPARTMENT = "DEPARTMENT"
    BUSINESS_STREET = "BUSINESS_STREET"
    BUSINESS_CITY = "BUSINESS_CITY"
    BUSINESS_STATE = "BUSINESS_STATE"
    BUSINESS_ZIP = "BUSINESS_ZIP"
    BUSINESS_COUNTRY = "BUSINESS_COUNTRY"
    PERSONAL_STREET = "PERSONAL_STREET"
    PERSONAL_CITY = "PERSONAL_CITY"
    PERSONAL_STATE = "PERSONAL_STATE"
    PERSONAL_ZIP = "PERSONAL_ZIP"
    PERSONAL_COUNTRY = "PERSONAL_COUNTRY"
    BUSINESS_PHONE = "BUSINESS_PHONE"
    BUSINESS_FAX = "BUSINESS_FAX"
    HOME_PHONE = "HOME_PHONE"
    MOBILE_PHONE = "MOBILE_PHONE"
    BUSINESS_WEBSITE = "BUSINESS_WEBSITE"
    PERSONAL_WEBSITE = "PERSONAL_WEBSITE"
    PICTURE = "PICTURE"
    TIMEZONE = "TIMEZONE"
    DATE_OF_BIRTH = "DATE_OF_BIRTH"

    __str__ = str.__str__


StandardFieldMappingOrStr: TypeAlias = Annotated[StandardFieldMapping | str, open_enum_validator(StandardFieldMapping)]
