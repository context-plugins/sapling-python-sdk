from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_safety_request import ApiV1SafetyRequest, ApiV1SafetyRequestDict
from ..api_v1_safety_request_sapling_safety import ApiV1SafetyRequestSaplingSafety, ApiV1SafetyRequestSaplingSafetyDict

ApiV1SafetyRequestSaplingSafetyOneOf: TypeAlias = Annotated[
    ApiV1SafetyRequest | ApiV1SafetyRequestSaplingSafety | Unknown, Field(union_mode="left_to_right")
]

ApiV1SafetyRequestSaplingSafetyOneOfDict: TypeAlias = ApiV1SafetyRequestDict | ApiV1SafetyRequestSaplingSafetyDict
