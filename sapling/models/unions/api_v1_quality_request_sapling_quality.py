from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_quality_request import ApiV1QualityRequest, ApiV1QualityRequestDict
from ..api_v1_quality_request1 import ApiV1QualityRequest1, ApiV1QualityRequest1Dict

ApiV1QualityRequestSaplingQuality: TypeAlias = Annotated[
    ApiV1QualityRequest | ApiV1QualityRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1QualityRequestSaplingQualityDict: TypeAlias = ApiV1QualityRequestDict | ApiV1QualityRequest1Dict
