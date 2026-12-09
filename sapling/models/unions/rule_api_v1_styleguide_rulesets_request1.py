from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..rule3 import Rule3, Rule3Dict

RuleApiV1StyleguideRulesetsRequest1: TypeAlias = Annotated[str | Rule3 | Unknown, Field(union_mode="left_to_right")]

RuleApiV1StyleguideRulesetsRequest1Dict: TypeAlias = str | Rule3Dict
