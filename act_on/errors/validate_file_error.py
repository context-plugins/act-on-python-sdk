from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_error_response import HttpErrorResponse

ValidateFileErrorBody: TypeAlias = HttpErrorResponse | dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _ValidateFileError:
    def map(self, status_code: int, content: bytes) -> ValidateFileErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return decode_json[HttpErrorResponse](content)
            case 403 | 409 | 415:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


validate_file_error_mapper: Final[ErrorMapper[ValidateFileErrorBody]] = _ValidateFileError()
