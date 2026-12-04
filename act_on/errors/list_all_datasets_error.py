from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.http_error_response import HttpErrorResponse

ListAllDatasetsErrorBody: TypeAlias = HttpErrorResponse | dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _ListAllDatasetsError:
    def map(self, status_code: int, content: bytes) -> ListAllDatasetsErrorBody:
        match status_code:
            case 400 | 401 | 500:
                return decode_json[HttpErrorResponse](content)
            case 403:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


list_all_datasets_error_mapper: Final[ErrorMapper[ListAllDatasetsErrorBody]] = _ListAllDatasetsError()
