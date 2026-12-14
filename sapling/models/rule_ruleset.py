from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuleRuleset(SdkBaseModel):
    description: Optional[str] = UNSET
    name: Optional[str] = UNSET


class RuleRulesetDict(TypedDict):
    description: NotRequired[str]
    name: NotRequired[str]
