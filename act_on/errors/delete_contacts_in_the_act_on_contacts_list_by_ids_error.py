from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteContactsInTheActOnContactsListByIdsErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _DeleteContactsInTheActOnContactsListByIdsError:
    def map(self, status_code: int, content: bytes) -> DeleteContactsInTheActOnContactsListByIdsErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


delete_contacts_in_the_act_on_contacts_list_by_ids_error_mapper: Final[
    ErrorMapper[DeleteContactsInTheActOnContactsListByIdsErrorBody]
] = _DeleteContactsInTheActOnContactsListByIdsError()
