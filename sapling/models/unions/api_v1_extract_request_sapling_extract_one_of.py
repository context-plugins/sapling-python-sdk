from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_extract_request import ApiV1ExtractRequest, ApiV1ExtractRequestDict
from ..api_v1_extract_request_sapling_extract import (
    ApiV1ExtractRequestSaplingExtract,
    ApiV1ExtractRequestSaplingExtractDict,
)

ApiV1ExtractRequestSaplingExtractOneOf: TypeAlias = Annotated[
    ApiV1ExtractRequest | ApiV1ExtractRequestSaplingExtract | Unknown, Field(union_mode="left_to_right")
]

ApiV1ExtractRequestSaplingExtractOneOfDict: TypeAlias = ApiV1ExtractRequestDict | ApiV1ExtractRequestSaplingExtractDict
