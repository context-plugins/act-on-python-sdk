from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetContactFromListBasedOnCookieIdOrEMailErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _GetContactFromListBasedOnCookieIdOrEMailError:
    def map(self, status_code: int, content: bytes) -> GetContactFromListBasedOnCookieIdOrEMailErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


get_contact_from_list_based_on_cookie_id_or_e_mail_error_mapper: Final[
    ErrorMapper[GetContactFromListBasedOnCookieIdOrEMailErrorBody]
] = _GetContactFromListBasedOnCookieIdOrEMailError()
