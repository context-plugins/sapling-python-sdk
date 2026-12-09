from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_classify_request import ApiV1ClassifyRequest, ApiV1ClassifyRequestDict
from ..api_v1_classify_request1 import ApiV1ClassifyRequest1, ApiV1ClassifyRequest1Dict

ApiV1ClassifyRequestSaplingClassify: TypeAlias = Annotated[
    ApiV1ClassifyRequest | ApiV1ClassifyRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1ClassifyRequestSaplingClassifyDict: TypeAlias = ApiV1ClassifyRequestDict | ApiV1ClassifyRequest1Dict
