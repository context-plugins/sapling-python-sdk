from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_complete_accept_response_sapling_accept_completion import (
    ApiV1CompleteAcceptResponseSaplingAcceptCompletion,
    ApiV1CompleteAcceptResponseSaplingAcceptCompletionDict,
)
from ..error import Error, ErrorDict

ApiV1CompleteAcceptResponseSaplingAcceptCompletionAnyOf: TypeAlias = Annotated[
    Error | ApiV1CompleteAcceptResponseSaplingAcceptCompletion | Unknown, Field(union_mode="left_to_right")
]

ApiV1CompleteAcceptResponseSaplingAcceptCompletionAnyOfDict: TypeAlias = (
    ErrorDict | ApiV1CompleteAcceptResponseSaplingAcceptCompletionDict
)
