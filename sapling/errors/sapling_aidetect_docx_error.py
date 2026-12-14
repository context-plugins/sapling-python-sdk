from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_docx_aidetect400_error_sapling_aidetect_docx import ApiV1DocxAidetect400ErrorSaplingAidetectDocx
from ..models.api_v1_docx_aidetect413_error_sapling_aidetect_docx import ApiV1DocxAidetect413ErrorSaplingAidetectDocx
from ..models.error import Error
from ..models.payment_required_model import PaymentRequiredModel

SaplingAidetectDocxErrorBody: TypeAlias = (
    ApiV1DocxAidetect400ErrorSaplingAidetectDocx
    | Error
    | PaymentRequiredModel
    | ApiV1DocxAidetect413ErrorSaplingAidetectDocx
    | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingAidetectDocxError:
    def map(self, status_code: int, content: bytes) -> SaplingAidetectDocxErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV1DocxAidetect400ErrorSaplingAidetectDocx](content)
            case 401 | 403 | 429 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[ApiV1DocxAidetect413ErrorSaplingAidetectDocx](content)
            case _:
                return RawError(status_code, content)


sapling_aidetect_docx_error_mapper: Final[ErrorMapper[SaplingAidetectDocxErrorBody]] = _SaplingAidetectDocxError()
