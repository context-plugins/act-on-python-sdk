from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateASegmentErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateASegmentError:
    def map(self, status_code: int, content: bytes) -> CreateASegmentErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 409 | 415:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_a_segment_error_mapper: Final[ErrorMapper[CreateASegmentErrorBody]] = _CreateASegmentError()
