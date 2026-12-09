from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..error import Error, ErrorDict
from ..payload_too_large1 import PayloadTooLarge1, PayloadTooLarge1Dict

ApiV1EditsAcceptResponseSaplingAcceptEdit: TypeAlias = Annotated[
    Error | PayloadTooLarge1 | Unknown, Field(union_mode="left_to_right")
]

ApiV1EditsAcceptResponseSaplingAcceptEditDict: TypeAlias = ErrorDict | PayloadTooLarge1Dict
