from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.payload_too_large1 import PayloadTooLarge1
from ..models.payment_required1 import PaymentRequired1
from ..models.unions.api_v1_edits_reject_response_sapling_reject_edit import ApiV1EditsRejectResponseSaplingRejectEdit

SaplingRejectEditErrorBody: TypeAlias = (
    ApiV1EditsRejectResponseSaplingRejectEdit | Error | PaymentRequired1 | PayloadTooLarge1 | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingRejectEditError:
    def map(self, status_code: int, content: bytes) -> SaplingRejectEditErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV1EditsRejectResponseSaplingRejectEdit](content)
            case 401 | 403 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequired1](content)
            case 413:
                return decode_json[PayloadTooLarge1](content)
            case _:
                return RawError(status_code, content)


sapling_reject_edit_error_mapper: Final[ErrorMapper[SaplingRejectEditErrorBody]] = _SaplingRejectEditError()
