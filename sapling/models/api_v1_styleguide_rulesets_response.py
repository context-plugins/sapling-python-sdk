from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1StyleguideRulesetsResponse(SdkBaseModel):
    deleted: Optional[str] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1StyleguideRulesetsResponseDict(TypedDict):
    deleted: NotRequired[str]
    usage: NotRequired[UsageVariantQtdtqdDict]
