from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetRejectedRecordsFromAnUploadErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _GetRejectedRecordsFromAnUploadError:
    def map(self, status_code: int, content: bytes) -> GetRejectedRecordsFromAnUploadErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


get_rejected_records_from_an_upload_error_mapper: Final[
    ErrorMapper[GetRejectedRecordsFromAnUploadErrorBody]
] = _GetRejectedRecordsFromAnUploadError()
