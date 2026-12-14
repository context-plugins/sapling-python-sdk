from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_inclusive_request import ApiV1InclusiveRequest, ApiV1InclusiveRequestDict
from ..api_v1_inclusive_request_sapling_inclusive import (
    ApiV1InclusiveRequestSaplingInclusive,
    ApiV1InclusiveRequestSaplingInclusiveDict,
)

ApiV1InclusiveRequestSaplingInclusiveOneOf: TypeAlias = Annotated[
    ApiV1InclusiveRequest | ApiV1InclusiveRequestSaplingInclusive | Unknown, Field(union_mode="left_to_right")
]

ApiV1InclusiveRequestSaplingInclusiveOneOfDict: TypeAlias = (
    ApiV1InclusiveRequestDict | ApiV1InclusiveRequestSaplingInclusiveDict
)
