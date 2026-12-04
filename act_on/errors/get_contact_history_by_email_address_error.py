from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetContactHistoryByEmailAddressErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetContactHistoryByEmailAddressError:
    def map(self, status_code: int, content: bytes) -> GetContactHistoryByEmailAddressErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 404 | 415:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_contact_history_by_email_address_error_mapper: Final[
    ErrorMapper[GetContactHistoryByEmailAddressErrorBody]
] = _GetContactHistoryByEmailAddressError()
