from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..label import Label, LabelDict

LabelApiV1ClassifyRequest: TypeAlias = Annotated[str | Label | Unknown, Field(union_mode="left_to_right")]

LabelApiV1ClassifyRequestDict: TypeAlias = str | LabelDict
