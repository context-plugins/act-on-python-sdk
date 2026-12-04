from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

AddAContactErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _AddAContactError:
    def map(self, status_code: int, content: bytes) -> AddAContactErrorBody:
        match status_code:
            case 400:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


add_a_contact_error_mapper: Final[ErrorMapper[AddAContactErrorBody]] = _AddAContactError()
