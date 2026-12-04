from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GetImportDefinitionByIdErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _GetImportDefinitionByIdError:
    def map(self, status_code: int, content: bytes) -> GetImportDefinitionByIdErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 401 | 404 | 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


get_import_definition_by_id_error_mapper: Final[
    ErrorMapper[GetImportDefinitionByIdErrorBody]
] = _GetImportDefinitionByIdError()
