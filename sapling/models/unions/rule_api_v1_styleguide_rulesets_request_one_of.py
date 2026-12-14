from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..rule_api_v1_styleguide_rulesets_request import (
    RuleApiV1StyleguideRulesetsRequest,
    RuleApiV1StyleguideRulesetsRequestDict,
)

RuleApiV1StyleguideRulesetsRequestOneOf: TypeAlias = Annotated[
    str | RuleApiV1StyleguideRulesetsRequest | Unknown, Field(union_mode="left_to_right")
]

RuleApiV1StyleguideRulesetsRequestOneOfDict: TypeAlias = str | RuleApiV1StyleguideRulesetsRequestDict
