from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_ingest_pdf_to_text400_error_sapling_pdf_to_text import ApiV1IngestPdfToText400ErrorSaplingPdfToText
from ..models.api_v1_ingest_pdf_to_text413_error_sapling_pdf_to_text import ApiV1IngestPdfToText413ErrorSaplingPdfToText
from ..models.error import Error
from ..models.payment_required_model import PaymentRequiredModel

SaplingPdfToTextErrorBody: TypeAlias = (
    ApiV1IngestPdfToText400ErrorSaplingPdfToText
    | Error
    | PaymentRequiredModel
    | ApiV1IngestPdfToText413ErrorSaplingPdfToText
    | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingPdfToTextError:
    def map(self, status_code: int, content: bytes) -> SaplingPdfToTextErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV1IngestPdfToText400ErrorSaplingPdfToText](content)
            case 401 | 403 | 429 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[ApiV1IngestPdfToText413ErrorSaplingPdfToText](content)
            case _:
                return RawError(status_code, content)


sapling_pdf_to_text_error_mapper: Final[ErrorMapper[SaplingPdfToTextErrorBody]] = _SaplingPdfToTextError()
