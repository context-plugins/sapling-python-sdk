from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.payment_required_model import PaymentRequiredModel
from ..models.rate_limited_model import RateLimitedModel

SaplingProfanityErrorBody: TypeAlias = Error | PaymentRequiredModel | RateLimitedModel | RawError


@dataclass(frozen=True, slots=True)
class _SaplingProfanityError:
    def map(self, status_code: int, content: bytes) -> SaplingProfanityErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 429:
                return decode_json[RateLimitedModel](content)
            case _:
                return RawError(status_code, content)


sapling_profanity_error_mapper: Final[ErrorMapper[SaplingProfanityErrorBody]] = _SaplingProfanityError()
