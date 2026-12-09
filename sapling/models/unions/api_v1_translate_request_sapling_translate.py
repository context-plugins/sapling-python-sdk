from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_translate_request import ApiV1TranslateRequest, ApiV1TranslateRequestDict
from ..api_v1_translate_request1 import ApiV1TranslateRequest1, ApiV1TranslateRequest1Dict

ApiV1TranslateRequestSaplingTranslate: TypeAlias = Annotated[
    ApiV1TranslateRequest | ApiV1TranslateRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1TranslateRequestSaplingTranslateDict: TypeAlias = ApiV1TranslateRequestDict | ApiV1TranslateRequest1Dict
