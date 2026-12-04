from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json

UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody: TypeAlias = dict[str, Any] | Any | RawError


@dataclass(frozen=True, slots=True)
class _UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedError:
    def map(
        self, status_code: int, content: bytes
    ) -> UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody:
        match status_code:
            case 400:
                return decode_json[dict[str, Any]](content)
            case 403 | 404 | 415:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


update_segment_if_its_a_direct_select_segment_only_the_name_can_be_updated_error_mapper: Final[
    ErrorMapper[UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedErrorBody]
] = _UpdateSegmentIfItsADirectSelectSegmentOnlyTheNameCanBeUpdatedError()
