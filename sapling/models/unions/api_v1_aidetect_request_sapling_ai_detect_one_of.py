from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_aidetect_request import ApiV1AidetectRequest, ApiV1AidetectRequestDict
from ..api_v1_aidetect_request_sapling_ai_detect import (
    ApiV1AidetectRequestSaplingAiDetect,
    ApiV1AidetectRequestSaplingAiDetectDict,
)

ApiV1AidetectRequestSaplingAiDetectOneOf: TypeAlias = Annotated[
    ApiV1AidetectRequest | ApiV1AidetectRequestSaplingAiDetect | Unknown, Field(union_mode="left_to_right")
]

ApiV1AidetectRequestSaplingAiDetectOneOfDict: TypeAlias = (
    ApiV1AidetectRequestDict | ApiV1AidetectRequestSaplingAiDetectDict
)
