from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_form_report400_error_get_form_report import Api1FormReport400ErrorGetFormReport

GetFormReportErrorBody: TypeAlias = Api1FormReport400ErrorGetFormReport | RawError


@dataclass(frozen=True, slots=True)
class _GetFormReportError:
    def map(self, status_code: int, content: bytes) -> GetFormReportErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1FormReport400ErrorGetFormReport](content)
            case _:
                return RawError(status_code, content)


get_form_report_error_mapper: Final[ErrorMapper[GetFormReportErrorBody]] = _GetFormReportError()
