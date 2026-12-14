from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_file_aidetect400_error_sapling_aidetect_file import ApiV1FileAidetect400ErrorSaplingAidetectFile
from ..models.api_v1_file_aidetect413_error_sapling_aidetect_file import ApiV1FileAidetect413ErrorSaplingAidetectFile
from ..models.error import Error
from ..models.payment_required_model import PaymentRequiredModel

SaplingAidetectFileErrorBody: TypeAlias = (
    ApiV1FileAidetect400ErrorSaplingAidetectFile
    | Error
    | PaymentRequiredModel
    | ApiV1FileAidetect413ErrorSaplingAidetectFile
    | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingAidetectFileError:
    def map(self, status_code: int, content: bytes) -> SaplingAidetectFileErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV1FileAidetect400ErrorSaplingAidetectFile](content)
            case 401 | 403 | 429 | 500:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[ApiV1FileAidetect413ErrorSaplingAidetectFile](content)
            case _:
                return RawError(status_code, content)


sapling_aidetect_file_error_mapper: Final[ErrorMapper[SaplingAidetectFileErrorBody]] = _SaplingAidetectFileError()
