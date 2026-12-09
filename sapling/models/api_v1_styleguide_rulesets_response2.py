from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ruleset import Ruleset, RulesetDict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1StyleguideRulesetsResponse2(SdkBaseModel):
    created: Optional[bool] = UNSET
    ruleset: Optional[Ruleset] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1StyleguideRulesetsResponse2Dict(TypedDict):
    created: NotRequired[bool]
    ruleset: NotRequired[RulesetDict]
    usage: NotRequired[UsageVariantQtdtqdDict]
