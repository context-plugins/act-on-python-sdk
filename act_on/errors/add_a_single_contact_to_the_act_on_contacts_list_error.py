from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

AddASingleContactToTheActOnContactsListErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _AddASingleContactToTheActOnContactsListError:
    def map(self, status_code: int, content: bytes) -> AddASingleContactToTheActOnContactsListErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 406 | 409 | 415:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


add_a_single_contact_to_the_act_on_contacts_list_error_mapper: Final[
    ErrorMapper[AddASingleContactToTheActOnContactsListErrorBody]
] = _AddASingleContactToTheActOnContactsListError()
