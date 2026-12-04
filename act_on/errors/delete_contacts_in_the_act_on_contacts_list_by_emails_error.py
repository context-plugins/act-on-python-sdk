from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteContactsInTheActOnContactsListByEmailsErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteContactsInTheActOnContactsListByEmailsError:
    def map(self, status_code: int, content: bytes) -> DeleteContactsInTheActOnContactsListByEmailsErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 406 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_contacts_in_the_act_on_contacts_list_by_emails_error_mapper: Final[
    ErrorMapper[DeleteContactsInTheActOnContactsListByEmailsErrorBody]
] = _DeleteContactsInTheActOnContactsListByEmailsError()
