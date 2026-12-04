from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_image400_error_add_an_image import Api1Image400ErrorAddAnImage

AddAnImageErrorBody: TypeAlias = Api1Image400ErrorAddAnImage | RawError


@dataclass(frozen=True, slots=True)
class _AddAnImageError:
    def map(self, status_code: int, content: bytes) -> AddAnImageErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1Image400ErrorAddAnImage](content)
            case _:
                return RawError(status_code, content)


add_an_image_error_mapper: Final[ErrorMapper[AddAnImageErrorBody]] = _AddAnImageError()
