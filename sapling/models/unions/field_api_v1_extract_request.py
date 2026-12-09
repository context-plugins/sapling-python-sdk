from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..field_model import FieldModel, FieldModelDict

FieldApiV1ExtractRequest: TypeAlias = Annotated[str | FieldModel | Unknown, Field(union_mode="left_to_right")]

FieldApiV1ExtractRequestDict: TypeAlias = str | FieldModelDict
