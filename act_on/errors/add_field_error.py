from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

AddFieldErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _AddFieldError:
    def map(self, status_code: int, content: bytes) -> AddFieldErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


add_field_error_mapper: Final[ErrorMapper[AddFieldErrorBody]] = _AddFieldError()
