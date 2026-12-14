from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_summarize429_error_sapling_summarize import ApiV1Summarize429ErrorSaplingSummarize
from ..models.error import Error
from ..models.payload_too_large_model import PayloadTooLargeModel
from ..models.payment_required_model import PaymentRequiredModel

SaplingSummarizeErrorBody: TypeAlias = (
    Error | PaymentRequiredModel | PayloadTooLargeModel | ApiV1Summarize429ErrorSaplingSummarize | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingSummarizeError:
    def map(self, status_code: int, content: bytes) -> SaplingSummarizeErrorBody:
        match status_code:
            case 400 | 401 | 500 | 502 | 503:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[PayloadTooLargeModel](content)
            case 429:
                return decode_json[ApiV1Summarize429ErrorSaplingSummarize](content)
            case _:
                return RawError(status_code, content)


sapling_summarize_error_mapper: Final[ErrorMapper[SaplingSummarizeErrorBody]] = _SaplingSummarizeError()
