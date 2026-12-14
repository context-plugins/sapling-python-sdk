from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_classify_request import ApiV1ClassifyRequest, ApiV1ClassifyRequestDict
from ..api_v1_classify_request_sapling_classify import (
    ApiV1ClassifyRequestSaplingClassify,
    ApiV1ClassifyRequestSaplingClassifyDict,
)

ApiV1ClassifyRequestSaplingClassifyOneOf: TypeAlias = Annotated[
    ApiV1ClassifyRequest | ApiV1ClassifyRequestSaplingClassify | Unknown, Field(union_mode="left_to_right")
]

ApiV1ClassifyRequestSaplingClassifyOneOfDict: TypeAlias = (
    ApiV1ClassifyRequestDict | ApiV1ClassifyRequestSaplingClassifyDict
)
