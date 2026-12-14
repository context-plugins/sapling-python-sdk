from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_edits_reject_response_sapling_reject_edit import (
    ApiV1EditsRejectResponseSaplingRejectEdit,
    ApiV1EditsRejectResponseSaplingRejectEditDict,
)
from ..error import Error, ErrorDict

ApiV1EditsRejectResponseSaplingRejectEditAnyOf: TypeAlias = Annotated[
    Error | ApiV1EditsRejectResponseSaplingRejectEdit | Unknown, Field(union_mode="left_to_right")
]

ApiV1EditsRejectResponseSaplingRejectEditAnyOfDict: TypeAlias = (
    ErrorDict | ApiV1EditsRejectResponseSaplingRejectEditDict
)
