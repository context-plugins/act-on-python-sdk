from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

RemoveContactsFromDirectSelectSegmentByEmailErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _RemoveContactsFromDirectSelectSegmentByEmailError:
    def map(self, status_code: int, content: bytes) -> RemoveContactsFromDirectSelectSegmentByEmailErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 404 | 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


remove_contacts_from_direct_select_segment_by_email_error_mapper: Final[
    ErrorMapper[RemoveContactsFromDirectSelectSegmentByEmailErrorBody]
] = _RemoveContactsFromDirectSelectSegmentByEmailError()
