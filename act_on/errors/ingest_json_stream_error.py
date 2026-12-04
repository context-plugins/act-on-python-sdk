from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_error_response import HttpErrorResponse

IngestJsonStreamErrorBody: TypeAlias = HttpErrorResponse | dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _IngestJsonStreamError:
    def map(self, status_code: int, content: bytes) -> IngestJsonStreamErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return decode_json[HttpErrorResponse](content)
            case 403 | 409 | 415:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


ingest_json_stream_error_mapper: Final[ErrorMapper[IngestJsonStreamErrorBody]] = _IngestJsonStreamError()
