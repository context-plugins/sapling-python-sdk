from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.payload_too_large_model import PayloadTooLargeModel
from ..models.rate_limited_model import RateLimitedModel

SaplingSaveStyleRulesetErrorBody: TypeAlias = Error | PayloadTooLargeModel | RateLimitedModel | RawError


@dataclass(frozen=True, slots=True)
class _SaplingSaveStyleRulesetError:
    def map(self, status_code: int, content: bytes) -> SaplingSaveStyleRulesetErrorBody:
        match status_code:
            case 400 | 401 | 403 | 500:
                return decode_json[Error](content)
            case 413:
                return decode_json[PayloadTooLargeModel](content)
            case 429:
                return decode_json[RateLimitedModel](content)
            case _:
                return RawError(status_code, content)


sapling_save_style_ruleset_error_mapper: Final[
    ErrorMapper[SaplingSaveStyleRulesetErrorBody]
] = _SaplingSaveStyleRulesetError()
