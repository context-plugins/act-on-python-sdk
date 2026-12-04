from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.ete_v1_email500_error_ete_request import EteV1Email500ErrorEteRequest
from ..models.unions.ete_v1_email_response_ete_request import EteV1EmailResponseEteRequest

EteRequestErrorBody: TypeAlias = EteV1EmailResponseEteRequest | EteV1Email500ErrorEteRequest | RawError


@dataclass(frozen=True, slots=True)
class _EteRequestError:
    def map(self, status_code: int, content: bytes) -> EteRequestErrorBody:
        match status_code:
            case 400:
                return decode_json[EteV1EmailResponseEteRequest](content)
            case 500:
                return decode_json[EteV1Email500ErrorEteRequest](content)
            case _:
                return RawError(status_code, content)


ete_request_error_mapper: Final[ErrorMapper[EteRequestErrorBody]] = _EteRequestError()
