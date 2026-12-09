from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_inclusive_request import ApiV1InclusiveRequest, ApiV1InclusiveRequestDict
from ..api_v1_inclusive_request1 import ApiV1InclusiveRequest1, ApiV1InclusiveRequest1Dict

ApiV1InclusiveRequestSaplingInclusive: TypeAlias = Annotated[
    ApiV1InclusiveRequest | ApiV1InclusiveRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1InclusiveRequestSaplingInclusiveDict: TypeAlias = ApiV1InclusiveRequestDict | ApiV1InclusiveRequest1Dict
