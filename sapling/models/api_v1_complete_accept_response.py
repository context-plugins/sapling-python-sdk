from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.result1 import Result1OrStr
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1CompleteAcceptResponse(SdkBaseModel):
    result: Optional[Result1OrStr] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1CompleteAcceptResponseDict(TypedDict):
    result: NotRequired[Result1OrStr]
    usage: NotRequired[UsageVariantQtdtqdDict]
