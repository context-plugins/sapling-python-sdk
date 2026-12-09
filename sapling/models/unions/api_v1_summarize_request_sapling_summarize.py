from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_summarize_request import ApiV1SummarizeRequest, ApiV1SummarizeRequestDict
from ..api_v1_summarize_request1 import ApiV1SummarizeRequest1, ApiV1SummarizeRequest1Dict

ApiV1SummarizeRequestSaplingSummarize: TypeAlias = Annotated[
    ApiV1SummarizeRequest | ApiV1SummarizeRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1SummarizeRequestSaplingSummarizeDict: TypeAlias = ApiV1SummarizeRequestDict | ApiV1SummarizeRequest1Dict
