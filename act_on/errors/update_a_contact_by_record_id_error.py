from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_list_record400_error_model import Api1ListRecord400ErrorModel

UpdateAContactByRecordIdErrorBody: TypeAlias = Api1ListRecord400ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _UpdateAContactByRecordIdError:
    def map(self, status_code: int, content: bytes) -> UpdateAContactByRecordIdErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1ListRecord400ErrorModel](content)
            case _:
                return RawError(status_code, content)


update_a_contact_by_record_id_error_mapper: Final[
    ErrorMapper[UpdateAContactByRecordIdErrorBody]
] = _UpdateAContactByRecordIdError()
