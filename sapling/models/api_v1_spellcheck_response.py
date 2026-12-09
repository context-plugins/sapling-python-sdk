from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .degraded_variant_mmkbdi import DegradedVariantMmkbdi, DegradedVariantMmkbdiDict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1SpellcheckResponse(SdkBaseModel):
    degraded: Optional[DegradedVariantMmkbdi] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1SpellcheckResponseDict(TypedDict):
    degraded: NotRequired[DegradedVariantMmkbdiDict]
    usage: NotRequired[UsageVariantQtdtqdDict]
