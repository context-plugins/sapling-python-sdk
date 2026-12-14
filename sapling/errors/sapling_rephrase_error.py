from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_rephrase429_error_sapling_rephrase import ApiV1Rephrase429ErrorSaplingRephrase
from ..models.error import Error
from ..models.payload_too_large_model import PayloadTooLargeModel
from ..models.payment_required_model import PaymentRequiredModel

SaplingRephraseErrorBody: TypeAlias = (
    Error | PaymentRequiredModel | PayloadTooLargeModel | ApiV1Rephrase429ErrorSaplingRephrase | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingRephraseError:
    def map(self, status_code: int, content: bytes) -> SaplingRephraseErrorBody:
        match status_code:
            case 400 | 401 | 500 | 503:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[PayloadTooLargeModel](content)
            case 429:
                return decode_json[ApiV1Rephrase429ErrorSaplingRephrase](content)
            case _:
                return RawError(status_code, content)


sapling_rephrase_error_mapper: Final[ErrorMapper[SaplingRephraseErrorBody]] = _SaplingRephraseError()
