from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_langdetect_request import ApiV1LangdetectRequest, ApiV1LangdetectRequestDict
from ..api_v1_langdetect_request_sapling_detect_language import (
    ApiV1LangdetectRequestSaplingDetectLanguage,
    ApiV1LangdetectRequestSaplingDetectLanguageDict,
)

ApiV1LangdetectRequestSaplingDetectLanguageOneOf: TypeAlias = Annotated[
    ApiV1LangdetectRequest | ApiV1LangdetectRequestSaplingDetectLanguage | Unknown, Field(union_mode="left_to_right")
]

ApiV1LangdetectRequestSaplingDetectLanguageOneOfDict: TypeAlias = (
    ApiV1LangdetectRequestDict | ApiV1LangdetectRequestSaplingDetectLanguageDict
)
