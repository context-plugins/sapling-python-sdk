from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1StyleguideResponse(SdkBaseModel):
    results: Optional[list[dict[str, Any]]] = UNSET
    """Present only for a batch (``texts``) request: one entry per input text, in input order, each shaped exactly like
    the single-text response."""

    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1StyleguideResponseDict(TypedDict):
    results: NotRequired[list[dict[str, Any]]]
    usage: NotRequired[UsageVariantQtdtqdDict]
