from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document import Document, DocumentDict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1FileExtractResponse(SdkBaseModel):
    data: Optional[dict[str, Any]] = UNSET
    document: Optional[Document] = UNSET
    fields: Optional[list[dict[str, Any]]] = UNSET
    missing: Optional[list[str]] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1FileExtractResponseDict(TypedDict):
    data: NotRequired[dict[str, Any]]
    document: NotRequired[DocumentDict]
    fields: NotRequired[list[dict[str, Any]]]
    missing: NotRequired[list[str]]
    usage: NotRequired[UsageVariantQtdtqdDict]
