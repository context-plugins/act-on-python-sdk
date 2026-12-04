from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.ucl_v2_import_contacts400_error_import_contacts import UclV2ImportContacts400ErrorImportContacts

ImportContactsErrorBody: TypeAlias = UclV2ImportContacts400ErrorImportContacts | Any | RawError


@dataclass(frozen=True, slots=True)
class _ImportContactsError:
    def map(self, status_code: int, content: bytes) -> ImportContactsErrorBody:
        match status_code:
            case 400:
                return decode_json[UclV2ImportContacts400ErrorImportContacts](content)
            case 401 | 403 | 413 | 415 | 500:
                return decode_json[Any](content)
            case _:
                return RawError(status_code, content)


import_contacts_error_mapper: Final[ErrorMapper[ImportContactsErrorBody]] = _ImportContactsError()
