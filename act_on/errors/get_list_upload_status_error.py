from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_list_status400_error_get_list_upload_status import Api1ListStatus400ErrorGetListUploadStatus

GetListUploadStatusErrorBody: TypeAlias = Api1ListStatus400ErrorGetListUploadStatus | RawError


@dataclass(frozen=True, slots=True)
class _GetListUploadStatusError:
    def map(self, status_code: int, content: bytes) -> GetListUploadStatusErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1ListStatus400ErrorGetListUploadStatus](content)
            case _:
                return RawError(status_code, content)


get_list_upload_status_error_mapper: Final[ErrorMapper[GetListUploadStatusErrorBody]] = _GetListUploadStatusError()
