from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api1_list_record400_error_model import Api1ListRecord400ErrorModel

DeleteAContactErrorBody: TypeAlias = Api1ListRecord400ErrorModel | RawError


@dataclass(frozen=True, slots=True)
class _DeleteAContactError:
    def map(self, status_code: int, content: bytes) -> DeleteAContactErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1ListRecord400ErrorModel](content)
            case _:
                return RawError(status_code, content)


delete_a_contact_error_mapper: Final[ErrorMapper[DeleteAContactErrorBody]] = _DeleteAContactError()
