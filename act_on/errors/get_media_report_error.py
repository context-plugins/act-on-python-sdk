from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_media_report400_error_get_media_report import Api1MediaReport400ErrorGetMediaReport

GetMediaReportErrorBody: TypeAlias = Api1MediaReport400ErrorGetMediaReport | RawError


@dataclass(frozen=True, slots=True)
class _GetMediaReportError:
    def map(self, status_code: int, content: bytes) -> GetMediaReportErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1MediaReport400ErrorGetMediaReport](content)
            case _:
                return RawError(status_code, content)


get_media_report_error_mapper: Final[ErrorMapper[GetMediaReportErrorBody]] = _GetMediaReportError()
