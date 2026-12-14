from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_summarize_request import ApiV1SummarizeRequest, ApiV1SummarizeRequestDict
from ..api_v1_summarize_request_sapling_summarize import (
    ApiV1SummarizeRequestSaplingSummarize,
    ApiV1SummarizeRequestSaplingSummarizeDict,
)

ApiV1SummarizeRequestSaplingSummarizeOneOf: TypeAlias = Annotated[
    ApiV1SummarizeRequest | ApiV1SummarizeRequestSaplingSummarize | Unknown, Field(union_mode="left_to_right")
]

ApiV1SummarizeRequestSaplingSummarizeOneOfDict: TypeAlias = (
    ApiV1SummarizeRequestDict | ApiV1SummarizeRequestSaplingSummarizeDict
)
