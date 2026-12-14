from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_sentence_split429_error_sapling_sentence_split import (
    ApiV1SentenceSplit429ErrorSaplingSentenceSplit,
)
from ..models.error import Error
from ..models.payload_too_large_model import PayloadTooLargeModel
from ..models.payment_required_model import PaymentRequiredModel

SaplingSentenceSplitErrorBody: TypeAlias = (
    Error | PaymentRequiredModel | PayloadTooLargeModel | ApiV1SentenceSplit429ErrorSaplingSentenceSplit | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingSentenceSplitError:
    def map(self, status_code: int, content: bytes) -> SaplingSentenceSplitErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[PayloadTooLargeModel](content)
            case 429:
                return decode_json[ApiV1SentenceSplit429ErrorSaplingSentenceSplit](content)
            case _:
                return RawError(status_code, content)


sapling_sentence_split_error_mapper: Final[ErrorMapper[SaplingSentenceSplitErrorBody]] = _SaplingSentenceSplitError()
