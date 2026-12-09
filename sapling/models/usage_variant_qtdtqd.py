from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UsageVariantQtdtqd(SdkBaseModel):
    characters: Optional[int] = UNSET


class UsageVariantQtdtqdDict(TypedDict):
    characters: NotRequired[int]
