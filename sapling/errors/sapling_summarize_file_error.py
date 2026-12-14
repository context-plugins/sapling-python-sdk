from __future__ import annotations

from dataclasses import dataclass
from typing import Final, TypeAlias

from ..core import ErrorMapper, RawError, decode_json
from ..models.api_v1_file_summarize400_error_sapling_summarize_file import (
    ApiV1FileSummarize400ErrorSaplingSummarizeFile,
)
from ..models.api_v1_file_summarize413_error_sapling_summarize_file import (
    ApiV1FileSummarize413ErrorSaplingSummarizeFile,
)
from ..models.api_v1_file_summarize429_error_sapling_summarize_file import (
    ApiV1FileSummarize429ErrorSaplingSummarizeFile,
)
from ..models.error import Error
from ..models.payment_required_model import PaymentRequiredModel

SaplingSummarizeFileErrorBody: TypeAlias = (
    ApiV1FileSummarize400ErrorSaplingSummarizeFile
    | Error
    | PaymentRequiredModel
    | ApiV1FileSummarize413ErrorSaplingSummarizeFile
    | ApiV1FileSummarize429ErrorSaplingSummarizeFile
    | RawError
)


@dataclass(frozen=True, slots=True)
class _SaplingSummarizeFileError:
    def map(self, status_code: int, content: bytes) -> SaplingSummarizeFileErrorBody:
        match status_code:
            case 400:
                return decode_json[ApiV1FileSummarize400ErrorSaplingSummarizeFile](content)
            case 401 | 403 | 500 | 502:
                return decode_json[Error](content)
            case 402:
                return decode_json[PaymentRequiredModel](content)
            case 413:
                return decode_json[ApiV1FileSummarize413ErrorSaplingSummarizeFile](content)
            case 429:
                return decode_json[ApiV1FileSummarize429ErrorSaplingSummarizeFile](content)
            case _:
                return RawError(status_code, content)


sapling_summarize_file_error_mapper: Final[ErrorMapper[SaplingSummarizeFileErrorBody]] = _SaplingSummarizeFileError()
