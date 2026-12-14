from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_paraphrase429_error_sapling_paraphrase import ApiV1Paraphrase429ErrorSaplingParaphrase
from ..models.error import Error
from ..models.payload_too_large_model import PayloadTooLargeModel
from ..models.payment_required_model import PaymentRequiredModel

SaplingParaphraseErrorBody: TypeAlias = (
    Error | PaymentRequiredModel | PayloadTooLargeModel | ApiV1Paraphrase429ErrorSaplingParaphrase | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingParaphraseError:
    def map(self, status_code: int, content: bytes) -> SaplingParaphraseErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[PayloadTooLargeModel](content)
            case 429:
                return decode_json[ApiV1Paraphrase429ErrorSaplingParaphrase](content)
            case _:
                return RawError(status_code, content)


sapling_paraphrase_error_mapper: Final[ErrorMapper[SaplingParaphraseErrorBody]] = _SaplingParaphraseError()
