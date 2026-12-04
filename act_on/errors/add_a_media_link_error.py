from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_medialink400_error_add_a_media_link import Api1Medialink400ErrorAddAMediaLink

AddAMediaLinkErrorBody: TypeAlias = Api1Medialink400ErrorAddAMediaLink | RawError


@dataclass(frozen=True, slots=True)
class _AddAMediaLinkError:
    def map(self, status_code: int, content: bytes) -> AddAMediaLinkErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1Medialink400ErrorAddAMediaLink](content)
            case _:
                return RawError(status_code, content)


add_a_media_link_error_mapper: Final[ErrorMapper[AddAMediaLinkErrorBody]] = _AddAMediaLinkError()
