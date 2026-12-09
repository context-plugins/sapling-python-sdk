from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.label2 import Label2OrInt
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1ProfanityResponse(SdkBaseModel):
    labels: Optional[list[Label2OrInt]] = UNSET
    toks: Optional[list[str]] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1ProfanityResponseDict(TypedDict):
    labels: NotRequired[list[Label2OrInt]]
    toks: NotRequired[list[str]]
    usage: NotRequired[UsageVariantQtdtqdDict]
