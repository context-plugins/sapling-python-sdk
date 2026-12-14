from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.rate_limited_model import RateLimitedModel

SaplingAccountStatusPostErrorBody: TypeAlias = Error | RateLimitedModel | RawError


@dataclass(frozen=True, slots=True)
class _SaplingAccountStatusPostError:
    def map(self, status_code: int, content: bytes) -> SaplingAccountStatusPostErrorBody:
        match status_code:
            case 401 | 403 | 500:
                return decode_json[Error](content)
            case 429:
                return decode_json[RateLimitedModel](content)
            case _:
                return RawError(status_code, content)


sapling_account_status_post_error_mapper: Final[
    ErrorMapper[SaplingAccountStatusPostErrorBody]
] = _SaplingAccountStatusPostError()
