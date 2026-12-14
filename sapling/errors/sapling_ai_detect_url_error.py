from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.payload_too_large_model import PayloadTooLargeModel
from ..models.payment_required_model import PaymentRequiredModel
from ..models.rate_limited_model import RateLimitedModel

SaplingAiDetectUrlErrorBody: TypeAlias = (
    Error | PaymentRequiredModel | PayloadTooLargeModel | RateLimitedModel | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingAiDetectUrlError:
    def map(self, status_code: int, content: bytes) -> SaplingAiDetectUrlErrorBody:
        match status_code:
            case 400 | 401 | 422 | 500 | 502 | 503:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[PayloadTooLargeModel](content)
            case 429:
                return decode_json[RateLimitedModel](content)
            case _:
                return RawError(status_code, content)


sapling_ai_detect_url_error_mapper: Final[ErrorMapper[SaplingAiDetectUrlErrorBody]] = _SaplingAiDetectUrlError()
