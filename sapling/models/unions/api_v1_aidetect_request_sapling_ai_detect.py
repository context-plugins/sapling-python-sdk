from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_aidetect_request import ApiV1AidetectRequest, ApiV1AidetectRequestDict
from ..api_v1_aidetect_request1 import ApiV1AidetectRequest1, ApiV1AidetectRequest1Dict

ApiV1AidetectRequestSaplingAiDetect: TypeAlias = Annotated[
    ApiV1AidetectRequest | ApiV1AidetectRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1AidetectRequestSaplingAiDetectDict: TypeAlias = ApiV1AidetectRequestDict | ApiV1AidetectRequest1Dict
