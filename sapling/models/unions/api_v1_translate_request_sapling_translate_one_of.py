from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_translate_request import ApiV1TranslateRequest, ApiV1TranslateRequestDict
from ..api_v1_translate_request_sapling_translate import (
    ApiV1TranslateRequestSaplingTranslate,
    ApiV1TranslateRequestSaplingTranslateDict,
)

ApiV1TranslateRequestSaplingTranslateOneOf: TypeAlias = Annotated[
    ApiV1TranslateRequest | ApiV1TranslateRequestSaplingTranslate | Unknown, Field(union_mode="left_to_right")
]

ApiV1TranslateRequestSaplingTranslateOneOfDict: TypeAlias = (
    ApiV1TranslateRequestDict | ApiV1TranslateRequestSaplingTranslateDict
)
