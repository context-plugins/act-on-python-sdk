from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_logo404_error_model import Api1Logo404ErrorModel

GetALogoErrorBody: TypeAlias = Api1Logo404ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _GetALogoError:
    def map(self, status_code: int, content: bytes) -> GetALogoErrorBody:
        match status_code:
            case 404:
                return decode_json[Api1Logo404ErrorModel](content)
            case _:
                return RawError(status_code, content)


get_a_logo_error_mapper: Final[ErrorMapper[GetALogoErrorBody]] = _GetALogoError()
