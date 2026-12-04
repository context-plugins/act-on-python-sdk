from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetImportStatusErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetImportStatusError:
    def map(self, status_code: int, content: bytes) -> GetImportStatusErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 401 | 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_import_status_error_mapper: Final[ErrorMapper[GetImportStatusErrorBody]] = _GetImportStatusError()
