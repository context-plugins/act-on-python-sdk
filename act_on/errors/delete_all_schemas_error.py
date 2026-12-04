from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_error_response import HttpErrorResponse

DeleteAllSchemasErrorBody: TypeAlias = HttpErrorResponse | dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAllSchemasError:
    def map(self, status_code: int, content: bytes) -> DeleteAllSchemasErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return decode_json[HttpErrorResponse](content)
            case 415:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


delete_all_schemas_error_mapper: Final[ErrorMapper[DeleteAllSchemasErrorBody]] = _DeleteAllSchemasError()
