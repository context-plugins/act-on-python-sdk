from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateFielddefinitionErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _UpdateFielddefinitionError:
    def map(self, status_code: int, content: bytes) -> UpdateFielddefinitionErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


update_fielddefinition_error_mapper: Final[ErrorMapper[UpdateFielddefinitionErrorBody]] = _UpdateFielddefinitionError()
