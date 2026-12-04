from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_media403_error_add_a_media_file import Api1Media403ErrorAddAMediaFile

AddAMediaFileErrorBody: TypeAlias = Api1Media403ErrorAddAMediaFile | RawError


@dataclass(frozen=True, slots=True)
class _AddAMediaFileError:
    def map(self, status_code: int, content: bytes) -> AddAMediaFileErrorBody:
        match status_code:
            case 403:
                return decode_json[Api1Media403ErrorAddAMediaFile](content)
            case _:
                return RawError(status_code, content)


add_a_media_file_error_mapper: Final[ErrorMapper[AddAMediaFileErrorBody]] = _AddAMediaFileError()
