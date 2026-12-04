from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_logo400_error_model import Api1Logo400ErrorModel
from ..models.api1_logo422_error_add_a_logo import Api1Logo422ErrorAddALogo

AddALogoErrorBody: TypeAlias = Api1Logo400ErrorModel | Api1Logo422ErrorAddALogo | RawError


@dataclass(frozen=True, slots=True)
class _AddALogoError:
    def map(self, status_code: int, content: bytes) -> AddALogoErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1Logo400ErrorModel](content)
            case 422:
                return decode_json[Api1Logo422ErrorAddALogo](content)
            case _:
                return RawError(status_code, content)


add_a_logo_error_mapper: Final[ErrorMapper[AddALogoErrorBody]] = _AddALogoError()
