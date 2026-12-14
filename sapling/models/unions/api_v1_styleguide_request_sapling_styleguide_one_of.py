from __future__ import annotations

from typing import Annotated, TypeAlias

from pydantic import Field

from ...core import Unknown
from ..api_v1_styleguide_request import ApiV1StyleguideRequest, ApiV1StyleguideRequestDict
from ..api_v1_styleguide_request_sapling_styleguide import (
    ApiV1StyleguideRequestSaplingStyleguide,
    ApiV1StyleguideRequestSaplingStyleguideDict,
)
from ..api_v1_styleguide_request_sapling_styleguide_with_optional_text import (
    ApiV1StyleguideRequestSaplingStyleguideWithOptionalText,
    ApiV1StyleguideRequestSaplingStyleguideWithOptionalTextDict,
)
from ..api_v1_styleguide_request_sapling_styleguide_with_required_rules import (
    ApiV1StyleguideRequestSaplingStyleguideWithRequiredRules,
    ApiV1StyleguideRequestSaplingStyleguideWithRequiredRulesDict,
)

ApiV1StyleguideRequestSaplingStyleguideOneOf: TypeAlias = Annotated[
    (
        ApiV1StyleguideRequest
        | ApiV1StyleguideRequestSaplingStyleguide
        | ApiV1StyleguideRequestSaplingStyleguideWithRequiredRules
        | ApiV1StyleguideRequestSaplingStyleguideWithOptionalText
        | Unknown
    ),
    Field(union_mode="left_to_right"),
]

ApiV1StyleguideRequestSaplingStyleguideOneOfDict: TypeAlias = (
    ApiV1StyleguideRequestDict
    | ApiV1StyleguideRequestSaplingStyleguideDict
    | ApiV1StyleguideRequestSaplingStyleguideWithRequiredRulesDict
    | ApiV1StyleguideRequestSaplingStyleguideWithOptionalTextDict
)
