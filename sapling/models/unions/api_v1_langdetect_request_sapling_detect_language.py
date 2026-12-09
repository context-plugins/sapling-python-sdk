from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_langdetect_request import ApiV1LangdetectRequest, ApiV1LangdetectRequestDict
from ..api_v1_langdetect_request1 import ApiV1LangdetectRequest1, ApiV1LangdetectRequest1Dict

ApiV1LangdetectRequestSaplingDetectLanguage: TypeAlias = Annotated[
    ApiV1LangdetectRequest | ApiV1LangdetectRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1LangdetectRequestSaplingDetectLanguageDict: TypeAlias = ApiV1LangdetectRequestDict | ApiV1LangdetectRequest1Dict
