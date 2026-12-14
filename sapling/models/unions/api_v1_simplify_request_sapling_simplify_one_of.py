from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_simplify_request import ApiV1SimplifyRequest, ApiV1SimplifyRequestDict
from ..api_v1_simplify_request_sapling_simplify import (
    ApiV1SimplifyRequestSaplingSimplify,
    ApiV1SimplifyRequestSaplingSimplifyDict,
)

ApiV1SimplifyRequestSaplingSimplifyOneOf: TypeAlias = Annotated[
    ApiV1SimplifyRequest | ApiV1SimplifyRequestSaplingSimplify | Unknown, Field(union_mode="left_to_right")
]

ApiV1SimplifyRequestSaplingSimplifyOneOfDict: TypeAlias = (
    ApiV1SimplifyRequestDict | ApiV1SimplifyRequestSaplingSimplifyDict
)
