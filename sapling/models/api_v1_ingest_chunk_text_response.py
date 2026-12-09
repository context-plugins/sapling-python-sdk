from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1IngestChunkTextResponse(SdkBaseModel):
    chunks: Optional[list[str]] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1IngestChunkTextResponseDict(TypedDict):
    chunks: NotRequired[list[str]]
    usage: NotRequired[UsageVariantQtdtqdDict]
