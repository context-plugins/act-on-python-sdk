from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_page_report400_error_get_landing_page_report import Api1PageReport400ErrorGetLandingPageReport

GetLandingPageReportErrorBody: TypeAlias = Api1PageReport400ErrorGetLandingPageReport | RawError


@dataclass(frozen=True, slots=True)
class _GetLandingPageReportError:
    def map(self, status_code: int, content: bytes) -> GetLandingPageReportErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1PageReport400ErrorGetLandingPageReport](content)
            case _:
                return RawError(status_code, content)


get_landing_page_report_error_mapper: Final[ErrorMapper[GetLandingPageReportErrorBody]] = _GetLandingPageReportError()
