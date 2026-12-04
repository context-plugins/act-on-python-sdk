from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedError:
    def map(
        self, status_code: int, content: bytes
    ) -> GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


get_contacts_from_the_act_on_contacts_list_specifying_the_fields_to_be_returned_error_mapper: Final[
    ErrorMapper[GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedErrorBody]
] = _GetContactsFromTheActOnContactsListSpecifyingTheFieldsToBeReturnedError()
