from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_media404_error_delete_a_media_object import Api1Media404ErrorDeleteAMediaObject

DeleteAMediaObjectErrorBody: TypeAlias = Api1Media404ErrorDeleteAMediaObject | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAMediaObjectError:
    def map(self, status_code: int, content: bytes) -> DeleteAMediaObjectErrorBody:
        match status_code:
            case 404:
                return decode_json[Api1Media404ErrorDeleteAMediaObject](content)
            case _:
                return RawError(status_code, content)


delete_a_media_object_error_mapper: Final[ErrorMapper[DeleteAMediaObjectErrorBody]] = _DeleteAMediaObjectError()
