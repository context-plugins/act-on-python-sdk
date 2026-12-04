from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_error_response import HttpErrorResponse

GetJobReportErrorBody: TypeAlias = HttpErrorResponse | RawError


@dataclass(frozen=True, slots=True)
class _GetJobReportError:
    def map(self, status_code: int, content: bytes) -> GetJobReportErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return decode_json[HttpErrorResponse](content)
            case 403 | 415:
                return RawError(status_code, content)
            case _:
                return RawError(status_code, content)


get_job_report_error_mapper: Final[ErrorMapper[GetJobReportErrorBody]] = _GetJobReportError()
