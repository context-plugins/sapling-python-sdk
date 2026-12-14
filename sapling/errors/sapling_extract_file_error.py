from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_file_extract400_error_sapling_extract_file import ApiV1FileExtract400ErrorSaplingExtractFile
from ..models.api_v1_file_extract413_error_sapling_extract_file import ApiV1FileExtract413ErrorSaplingExtractFile
from ..models.api_v1_file_extract429_error_sapling_extract_file import ApiV1FileExtract429ErrorSaplingExtractFile
from ..models.error import Error
from ..models.payment_required_model import PaymentRequiredModel

SaplingExtractFileErrorBody: TypeAlias = (
    ApiV1FileExtract400ErrorSaplingExtractFile
    | Error
    | PaymentRequiredModel
    | ApiV1FileExtract413ErrorSaplingExtractFile
    | ApiV1FileExtract429ErrorSaplingExtractFile
    | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingExtractFileError:
    def map(self, status_code: int, content: bytes) -> SaplingExtractFileErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV1FileExtract400ErrorSaplingExtractFile](content)
            case 401 | 403 | 500 | 502:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[ApiV1FileExtract413ErrorSaplingExtractFile](content)
            case 429:
                return decode_json[ApiV1FileExtract429ErrorSaplingExtractFile](content)
            case _:
                return RawError(status_code, content)


sapling_extract_file_error_mapper: Final[ErrorMapper[SaplingExtractFileErrorBody]] = _SaplingExtractFileError()
