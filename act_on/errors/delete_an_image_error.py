from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_image404_error_delete_an_image import Api1Image404ErrorDeleteAnImage

DeleteAnImageErrorBody: TypeAlias = Api1Image404ErrorDeleteAnImage | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAnImageError:
    def map(self, status_code: int, content: bytes) -> DeleteAnImageErrorBody:
        match status_code:
            case 404:
                return decode_json[Api1Image404ErrorDeleteAnImage](content)
            case _:
                return RawError(status_code, content)


delete_an_image_error_mapper: Final[ErrorMapper[DeleteAnImageErrorBody]] = _DeleteAnImageError()
