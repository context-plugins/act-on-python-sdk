from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

TestApiErrorBody: TypeAlias = Any | RawError


@dataclass(frozen=True, slots=True)
class _TestApiError:
    def map(self, status_code: int, content: bytes) -> TestApiErrorBody:
        match status_code:
            case 400:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


test_api_error_mapper: Final[ErrorMapper[TestApiErrorBody]] = _TestApiError()
