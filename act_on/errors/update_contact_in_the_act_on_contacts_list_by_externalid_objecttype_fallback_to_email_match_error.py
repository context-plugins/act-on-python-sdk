from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody: TypeAlias = (
    dict[str, Any] | Any | RawError
)


@dataclass(frozen=True, slots=True)
class _UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchError:
    def map(
        self, status_code: int, content: bytes
    ) -> UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 406 | 415:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


update_contact_in_the_act_on_contacts_list_by_externalid_objecttype_fallback_to_email_match_error_mapper: Final[
    ErrorMapper[UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchErrorBody]
] = _UpdateContactInTheActOnContactsListByExternalidObjecttypeFallbackToEmailMatchError()
