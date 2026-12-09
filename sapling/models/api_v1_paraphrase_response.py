from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .result11 import Result11, Result11Dict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1ParaphraseResponse(SdkBaseModel):
    results: Optional[list[Result11]] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1ParaphraseResponseDict(TypedDict):
    results: NotRequired[list[Result11Dict]]
    usage: NotRequired[UsageVariantQtdtqdDict]
