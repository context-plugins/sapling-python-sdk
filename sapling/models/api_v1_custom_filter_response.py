from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_filter import CustomFilter, CustomFilterDict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1CustomFilterResponse(SdkBaseModel):
    custom_filters: Optional[list[CustomFilter]] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1CustomFilterResponseDict(TypedDict):
    custom_filters: NotRequired[list[CustomFilterDict]]
    usage: NotRequired[UsageVariantQtdtqdDict]
