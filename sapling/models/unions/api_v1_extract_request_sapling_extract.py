from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_extract_request import ApiV1ExtractRequest, ApiV1ExtractRequestDict
from ..api_v1_extract_request1 import ApiV1ExtractRequest1, ApiV1ExtractRequest1Dict

ApiV1ExtractRequestSaplingExtract: TypeAlias = Annotated[
    ApiV1ExtractRequest | ApiV1ExtractRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1ExtractRequestSaplingExtractDict: TypeAlias = ApiV1ExtractRequestDict | ApiV1ExtractRequest1Dict
