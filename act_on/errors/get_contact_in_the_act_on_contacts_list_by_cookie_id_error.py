from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetContactInTheActOnContactsListByCookieIdErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetContactInTheActOnContactsListByCookieIdError:
    def map(self, status_code: int, content: bytes) -> GetContactInTheActOnContactsListByCookieIdErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 404 | 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_contact_in_the_act_on_contacts_list_by_cookie_id_error_mapper: Final[
    ErrorMapper[GetContactInTheActOnContactsListByCookieIdErrorBody]
] = _GetContactInTheActOnContactsListByCookieIdError()
