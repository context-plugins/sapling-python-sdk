from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.payment_required_model import PaymentRequiredModel

SaplingApiQuotaUsageErrorBody: TypeAlias = Error | PaymentRequiredModel | RawError


@dataclass(frozen=True, slots=True)
class _SaplingApiQuotaUsageError:
    def map(self, status_code: int, content: bytes) -> SaplingApiQuotaUsageErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case _:
                return RawError(status_code, content)


sapling_api_quota_usage_error_mapper: Final[ErrorMapper[SaplingApiQuotaUsageErrorBody]] = _SaplingApiQuotaUsageError()
