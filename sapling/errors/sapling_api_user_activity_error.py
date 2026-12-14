from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.payload_too_large_model import PayloadTooLargeModel
from ..models.payment_required_model import PaymentRequiredModel

SaplingApiUserActivityErrorBody: TypeAlias = Error | PaymentRequiredModel | PayloadTooLargeModel | RawError


@dataclass(frozen=True, slots=True)
class _SaplingApiUserActivityError:
    def map(self, status_code: int, content: bytes) -> SaplingApiUserActivityErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[PayloadTooLargeModel](content)
            case _:
                return RawError(status_code, content)


sapling_api_user_activity_error_mapper: Final[
    ErrorMapper[SaplingApiUserActivityErrorBody]
] = _SaplingApiUserActivityError()
