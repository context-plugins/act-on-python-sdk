from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetSchemaErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetSchemaError:
    def map(self, status_code: int, content: bytes) -> GetSchemaErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 415:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_schema_error_mapper: Final[ErrorMapper[GetSchemaErrorBody]] = _GetSchemaError()
