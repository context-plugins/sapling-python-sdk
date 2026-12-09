from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_safety_request import ApiV1SafetyRequest, ApiV1SafetyRequestDict
from ..api_v1_safety_request1 import ApiV1SafetyRequest1, ApiV1SafetyRequest1Dict

ApiV1SafetyRequestSaplingSafety: TypeAlias = Annotated[
    ApiV1SafetyRequest | ApiV1SafetyRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1SafetyRequestSaplingSafetyDict: TypeAlias = ApiV1SafetyRequestDict | ApiV1SafetyRequest1Dict
