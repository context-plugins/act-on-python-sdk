from __future__ import annotations

from typing import Any

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UclV2ContactEmailRequest(SdkBaseModel):
    acton_primary_score: Optional[str] = Field(default=UNSET, alias="actonPrimaryScore")
    """The contact's Act-On primary score"""

    business_city: Optional[str] = Field(default=UNSET, alias="businessCity")
    """The contact's business city"""

    business_country: Optional[str] = Field(default=UNSET, alias="businessCountry")
    """The contact's business country"""

    business_fax: Optional[str] = Field(default=UNSET, alias="businessFax")
    """The contact's business fax number"""

    business_phone: Optional[str] = Field(default=UNSET, alias="businessPhone")
    """The contact's business phone number"""

    business_state: Optional[str] = Field(default=UNSET, alias="businessState")
    """The contact's business state"""

    business_street: Optional[str] = Field(default=UNSET, alias="businessStreet")
    """The contact's business street address"""

    business_website: Optional[str] = Field(default=UNSET, alias="businessWebsite")
    """The contact's business website"""

    business_zip: Optional[str] = Field(default=UNSET, alias="businessZip")
    """The contact's business zip code"""

    company: Optional[str] = UNSET
    """The contact's company name"""

    created_date: Optional[str] = Field(default=UNSET, alias="createdDate")
    """The contact's created date"""

    custom_fields: Optional[dict[str, Any]] = Field(default=UNSET, alias="customFields")
    """Custom field data by column index"""

    date_of_birth: Optional[str] = Field(default=UNSET, alias="dateOfBirth")
    """The contact's Act-On date of birth in format YYY-MM-DD"""

    department: Optional[str] = UNSET
    """The contact's department"""

    email: Optional[str] = UNSET
    """The contact's email address"""

    external_id: Optional[str] = Field(default=UNSET, alias="externalId")
    """The external system id of the contact"""

    first_name: Optional[str] = Field(default=UNSET, alias="firstName")
    """The contact's first name"""

    home_phone: Optional[str] = Field(default=UNSET, alias="homePhone")
    """The contact's home phone number"""

    id: Optional[str] = UNSET
    """The Act-On contacts id of the contact"""

    last_name: Optional[str] = Field(default=UNSET, alias="lastName")
    """The contact's last name"""

    legacy_record_id: Optional[str] = Field(default=UNSET, alias="legacyRecordId")
    """The legacy record id of the contact"""

    middle_name: Optional[str] = Field(default=UNSET, alias="middleName")
    """The contact's middle name"""

    mobile_phone: Optional[str] = Field(default=UNSET, alias="mobilePhone")
    """The contact's mobile phone number"""

    object_type: Optional[str] = Field(default=UNSET, alias="objectType")
    """The object type of the contact in an external system"""

    personal_city: Optional[str] = Field(default=UNSET, alias="personalCity")
    """The contact's personal city"""

    personal_country: Optional[str] = Field(default=UNSET, alias="personalCountry")
    """The contact's personal country"""

    personal_state: Optional[str] = Field(default=UNSET, alias="personalState")
    """The contact's personal state"""

    personal_street: Optional[str] = Field(default=UNSET, alias="personalStreet")
    """The contact's personal street address"""

    personal_website: Optional[str] = Field(default=UNSET, alias="personalWebsite")
    """The contact's personal website"""

    personal_zip: Optional[str] = Field(default=UNSET, alias="personalZip")
    """The contact's personal zip code"""

    picture: Optional[str] = UNSET
    """A URL to the contact's picture"""

    timezone: Optional[str] = UNSET
    """The contact's timezone"""

    title: Optional[str] = UNSET
    """The contact's job title"""

    updated_date: Optional[str] = Field(default=UNSET, alias="updatedDate")
    """The contact's updated date"""


class UclV2ContactEmailRequestDict(TypedDict):
    acton_primary_score: NotRequired[str]
    business_city: NotRequired[str]
    business_country: NotRequired[str]
    business_fax: NotRequired[str]
    business_phone: NotRequired[str]
    business_state: NotRequired[str]
    business_street: NotRequired[str]
    business_website: NotRequired[str]
    business_zip: NotRequired[str]
    company: NotRequired[str]
    created_date: NotRequired[str]
    custom_fields: NotRequired[dict[str, Any]]
    date_of_birth: NotRequired[str]
    department: NotRequired[str]
    email: NotRequired[str]
    external_id: NotRequired[str]
    first_name: NotRequired[str]
    home_phone: NotRequired[str]
    id: NotRequired[str]
    last_name: NotRequired[str]
    legacy_record_id: NotRequired[str]
    middle_name: NotRequired[str]
    mobile_phone: NotRequired[str]
    object_type: NotRequired[str]
    personal_city: NotRequired[str]
    personal_country: NotRequired[str]
    personal_state: NotRequired[str]
    personal_street: NotRequired[str]
    personal_website: NotRequired[str]
    personal_zip: NotRequired[str]
    picture: NotRequired[str]
    timezone: NotRequired[str]
    title: NotRequired[str]
    updated_date: NotRequired[str]
