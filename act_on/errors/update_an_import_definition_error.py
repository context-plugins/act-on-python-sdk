from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateAnImportDefinitionErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _UpdateAnImportDefinitionError:
    def map(self, status_code: int, content: bytes) -> UpdateAnImportDefinitionErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


update_an_import_definition_error_mapper: Final[
    ErrorMapper[UpdateAnImportDefinitionErrorBody]
] = _UpdateAnImportDefinitionError()
