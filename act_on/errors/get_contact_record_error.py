from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_list_record400_error_model import Api1ListRecord400ErrorModel

GetContactRecordErrorBody: TypeAlias = Api1ListRecord400ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _GetContactRecordError:
    def map(self, status_code: int, content: bytes) -> GetContactRecordErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1ListRecord400ErrorModel](content)
            case _:
                return RawError(status_code, content)


get_contact_record_error_mapper: Final[ErrorMapper[GetContactRecordErrorBody]] = _GetContactRecordError()
