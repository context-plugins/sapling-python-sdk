from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.error import Error
from ..models.payment_required_model import PaymentRequiredModel

SaplingListDictionaryErrorBody: TypeAlias = Error | PaymentRequiredModel | RawError


@dataclass(frozen=True, slots=True)
class _SaplingListDictionaryError:
    def map(self, status_code: int, content: bytes) -> SaplingListDictionaryErrorBody:
        match status_code:
            case 401 | 403 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case _:
                return RawError(status_code, content)


sapling_list_dictionary_error_mapper: Final[ErrorMapper[SaplingListDictionaryErrorBody]] = _SaplingListDictionaryError()
