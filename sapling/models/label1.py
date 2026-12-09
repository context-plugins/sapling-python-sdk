from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Label1(SdkBaseModel):
    description: Optional[str] = UNSET
    name: Optional[str] = UNSET


class Label1Dict(TypedDict):
    description: NotRequired[str]
    name: NotRequired[str]
