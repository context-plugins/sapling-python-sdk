from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_ingest_docx_to_text400_error_sapling_docx_to_text import (
    ApiV1IngestDocxToText400ErrorSaplingDocxToText,
)
from ..models.api_v1_ingest_docx_to_text413_error_sapling_docx_to_text import (
    ApiV1IngestDocxToText413ErrorSaplingDocxToText,
)
from ..models.error import Error
from ..models.payment_required_model import PaymentRequiredModel

SaplingDocxToTextErrorBody: TypeAlias = (
    ApiV1IngestDocxToText400ErrorSaplingDocxToText
    | Error
    | PaymentRequiredModel
    | ApiV1IngestDocxToText413ErrorSaplingDocxToText
    | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingDocxToTextError:
    def map(self, status_code: int, content: bytes) -> SaplingDocxToTextErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV1IngestDocxToText400ErrorSaplingDocxToText](content)
            case 401 | 403 | 429 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[ApiV1IngestDocxToText413ErrorSaplingDocxToText](content)
            case _:
                return RawError(status_code, content)


sapling_docx_to_text_error_mapper: Final[ErrorMapper[SaplingDocxToTextErrorBody]] = _SaplingDocxToTextError()
