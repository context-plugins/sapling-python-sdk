from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.type import TypeOrStr


class Field1(SdkBaseModel):
    description: Optional[str] = UNSET
    name: Optional[str] = UNSET
    required: Optional[bool] = UNSET
    """Hint that the field should be present; it is still reported missing rather than guessed."""

    type_: Optional[TypeOrStr] = Field(default=UNSET, alias="type")


class Field1Dict(TypedDict):
    description: NotRequired[str]
    name: NotRequired[str]
    required: NotRequired[bool]
    type_: NotRequired[TypeOrStr]
