from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_edits_accept_response_sapling_accept_edit import (
    ApiV1EditsAcceptResponseSaplingAcceptEdit,
    ApiV1EditsAcceptResponseSaplingAcceptEditDict,
)
from ..error import Error, ErrorDict

ApiV1EditsAcceptResponseSaplingAcceptEditAnyOf: TypeAlias = Annotated[
    Error | ApiV1EditsAcceptResponseSaplingAcceptEdit | Unknown, Field(union_mode="left_to_right")
]

ApiV1EditsAcceptResponseSaplingAcceptEditAnyOfDict: TypeAlias = (
    ErrorDict | ApiV1EditsAcceptResponseSaplingAcceptEditDict
)
