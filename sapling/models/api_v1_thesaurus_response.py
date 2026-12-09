from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1ThesaurusResponse(SdkBaseModel):
    neighbors: Optional[list[list[Any]]] = UNSET
    """[similarity, term] pairs."""

    synonyms: Optional[list[str]] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1ThesaurusResponseDict(TypedDict):
    neighbors: NotRequired[list[list[Any]]]
    synonyms: NotRequired[list[str]]
    usage: NotRequired[UsageVariantQtdtqdDict]
