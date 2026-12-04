from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

GrantTypePasswordScottErrorBody: TypeAlias = dict[str, Any] | RawError


@dataclass(frozen=True, slots=True)
class _GrantTypePasswordScottError:
    def map(self, status_code: int, content: bytes) -> GrantTypePasswordScottErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case _:
                return RawError(status_code, content)


grant_type_password_scott_error_mapper: Final[
    ErrorMapper[GrantTypePasswordScottErrorBody]
] = _GrantTypePasswordScottError()
