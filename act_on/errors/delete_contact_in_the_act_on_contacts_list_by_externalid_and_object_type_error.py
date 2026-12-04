from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteContactInTheActOnContactsListByExternalidAndObjectTypeError:
    def map(
        self, status_code: int, content: bytes
    ) -> DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 404 | 406 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_contact_in_the_act_on_contacts_list_by_externalid_and_object_type_error_mapper: Final[
    ErrorMapper[DeleteContactInTheActOnContactsListByExternalidAndObjectTypeErrorBody]
] = _DeleteContactInTheActOnContactsListByExternalidAndObjectTypeError()
