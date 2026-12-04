from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_message_report400_error_model import Api1MessageReport400ErrorModel
from ..models.api1_message_report404_error_get_message_report_drilldown import (
    Api1MessageReport404ErrorGetMessageReportDrilldown,
)

GetMessageReportDrilldownErrorBody: TypeAlias = (
    Api1MessageReport400ErrorModel | Api1MessageReport404ErrorGetMessageReportDrilldown | RawError
)


@dataclass(frozen=True, slots=True)
class _GetMessageReportDrilldownError:
    def map(self, status_code: int, content: bytes) -> GetMessageReportDrilldownErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1MessageReport400ErrorModel](content)
            case 404:
                return decode_json[Api1MessageReport404ErrorGetMessageReportDrilldown](content)
            case _:
                return RawError(status_code, content)


get_message_report_drilldown_error_mapper: Final[
    ErrorMapper[GetMessageReportDrilldownErrorBody]
] = _GetMessageReportDrilldownError()
