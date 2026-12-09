from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..rule import Rule, RuleDict

RuleApiV1StyleguideRequest: TypeAlias = Annotated[str | Rule | Unknown, Field(union_mode="left_to_right")]

RuleApiV1StyleguideRequestDict: TypeAlias = str | RuleDict
