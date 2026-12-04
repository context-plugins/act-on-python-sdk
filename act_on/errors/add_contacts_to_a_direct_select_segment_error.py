from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

AddContactsToADirectSelectSegmentErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _AddContactsToADirectSelectSegmentError:
    def map(self, status_code: int, content: bytes) -> AddContactsToADirectSelectSegmentErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


add_contacts_to_a_direct_select_segment_error_mapper: Final[
    ErrorMapper[AddContactsToADirectSelectSegmentErrorBody]
] = _AddContactsToADirectSelectSegmentError()
