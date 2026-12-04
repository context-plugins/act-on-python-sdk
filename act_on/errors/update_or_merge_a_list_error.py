from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.unions.api1_list_response_update_or_merge_a_list_one_of import Api1ListResponseUpdateOrMergeAListOneOf

UpdateOrMergeAListErrorBody: TypeAlias = Api1ListResponseUpdateOrMergeAListOneOf | RawError


@dataclass(frozen=True, slots=True)
class _UpdateOrMergeAListError:
    def map(self, status_code: int, content: bytes) -> UpdateOrMergeAListErrorBody:
        match status_code:
            case 400:
                return decode_json[Api1ListResponseUpdateOrMergeAListOneOf](content)
            case _:
                return RawError(status_code, content)


update_or_merge_a_list_error_mapper: Final[ErrorMapper[UpdateOrMergeAListErrorBody]] = _UpdateOrMergeAListError()
