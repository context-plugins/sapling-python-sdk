from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_simplify_request import ApiV1SimplifyRequest, ApiV1SimplifyRequestDict
from ..api_v1_simplify_request1 import ApiV1SimplifyRequest1, ApiV1SimplifyRequest1Dict

ApiV1SimplifyRequestSaplingSimplify: TypeAlias = Annotated[
    ApiV1SimplifyRequest | ApiV1SimplifyRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1SimplifyRequestSaplingSimplifyDict: TypeAlias = ApiV1SimplifyRequestDict | ApiV1SimplifyRequest1Dict
