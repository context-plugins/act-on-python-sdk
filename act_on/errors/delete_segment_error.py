from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

DeleteSegmentErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _DeleteSegmentError:
    def map(self, status_code: int, content: bytes) -> DeleteSegmentErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 403 | 404 | 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


delete_segment_error_mapper: Final[ErrorMapper[DeleteSegmentErrorBody]] = _DeleteSegmentError()
