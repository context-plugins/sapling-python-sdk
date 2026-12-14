from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RuleApiV1StyleguideRulesetsRequest(SdkBaseModel):
    description: Optional[str] = UNSET
    name: str


class RuleApiV1StyleguideRulesetsRequestDict(TypedDict):
    description: NotRequired[str]
    name: str
