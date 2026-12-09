from __future__ import annotations

from typing_extensions import TypedDict

from ..core import SdkBaseModel
from .enums.reason import ReasonOrStr


class DegradedVariantMmkbdi(SdkBaseModel):
    reason: ReasonOrStr
    sentences_degraded: int
    sentences_total: int


class DegradedVariantMmkbdiDict(TypedDict):
    reason: ReasonOrStr
    sentences_degraded: int
    sentences_total: int
