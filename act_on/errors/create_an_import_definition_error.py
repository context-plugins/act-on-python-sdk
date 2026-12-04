from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

CreateAnImportDefinitionErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _CreateAnImportDefinitionError:
    def map(self, status_code: int, content: bytes) -> CreateAnImportDefinitionErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 401 | 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


create_an_import_definition_error_mapper: Final[
    ErrorMapper[CreateAnImportDefinitionErrorBody]
] = _CreateAnImportDefinitionError()
