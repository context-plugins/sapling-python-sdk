from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_ner_request import ApiV1NerRequest, ApiV1NerRequestDict
from ..api_v1_ner_request_sapling_ner import ApiV1NerRequestSaplingNer, ApiV1NerRequestSaplingNerDict

ApiV1NerRequestSaplingNerOneOf: TypeAlias = Annotated[
    ApiV1NerRequest | ApiV1NerRequestSaplingNer | Unknown, Field(union_mode="left_to_right")
]

ApiV1NerRequestSaplingNerOneOfDict: TypeAlias = ApiV1NerRequestDict | ApiV1NerRequestSaplingNerDict
