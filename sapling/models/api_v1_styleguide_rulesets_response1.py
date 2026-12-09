from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ruleset import Ruleset, RulesetDict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1StyleguideRulesetsResponse1(SdkBaseModel):
    rulesets: Optional[list[Ruleset]] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1StyleguideRulesetsResponse1Dict(TypedDict):
    rulesets: NotRequired[list[RulesetDict]]
    usage: NotRequired[UsageVariantQtdtqdDict]
