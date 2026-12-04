from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetContactInTheActOnContactsListByIdErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetContactInTheActOnContactsListByIdError:
    def map(self, status_code: int, content: bytes) -> GetContactInTheActOnContactsListByIdErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 404 | 406 | 415:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_contact_in_the_act_on_contacts_list_by_id_error_mapper: Final[
    ErrorMapper[GetContactInTheActOnContactsListByIdErrorBody]
] = _GetContactInTheActOnContactsListByIdError()
