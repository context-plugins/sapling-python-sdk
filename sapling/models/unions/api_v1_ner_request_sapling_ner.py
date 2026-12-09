from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_ner_request import ApiV1NerRequest, ApiV1NerRequestDict
from ..api_v1_ner_request1 import ApiV1NerRequest1, ApiV1NerRequest1Dict

ApiV1NerRequestSaplingNer: TypeAlias = Annotated[
    ApiV1NerRequest | ApiV1NerRequest1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1NerRequestSaplingNerDict: TypeAlias = ApiV1NerRequestDict | ApiV1NerRequest1Dict
