from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_quality_request import ApiV1QualityRequest, ApiV1QualityRequestDict
from ..api_v1_quality_request_sapling_quality import (
    ApiV1QualityRequestSaplingQuality,
    ApiV1QualityRequestSaplingQualityDict,
)

ApiV1QualityRequestSaplingQualityOneOf: TypeAlias = Annotated[
    ApiV1QualityRequest | ApiV1QualityRequestSaplingQuality | Unknown, Field(union_mode="left_to_right")
]

ApiV1QualityRequestSaplingQualityOneOfDict: TypeAlias = ApiV1QualityRequestDict | ApiV1QualityRequestSaplingQualityDict
