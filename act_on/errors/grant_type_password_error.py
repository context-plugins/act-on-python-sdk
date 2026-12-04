from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GrantTypePasswordErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _GrantTypePasswordError:
    def map(self, status_code: int, content: bytes) -> GrantTypePasswordErrorBody:
        match status_code:
            case 401 | 403:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


grant_type_password_error_mapper: Final[ErrorMapper[GrantTypePasswordErrorBody]] = _GrantTypePasswordError()
