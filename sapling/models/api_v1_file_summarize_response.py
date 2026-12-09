from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .document import Document, DocumentDict
from .enums.length import LengthOrStr
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1FileSummarizeResponse(SdkBaseModel):
    document: Optional[Document] = UNSET
    key_points: Optional[list[str]] = UNSET
    length: Optional[LengthOrStr] = UNSET
    result: Optional[str] = UNSET
    """Same as ``summary`` (legacy key)."""

    summary: Optional[str] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1FileSummarizeResponseDict(TypedDict):
    document: NotRequired[DocumentDict]
    key_points: NotRequired[list[str]]
    length: NotRequired[LengthOrStr]
    result: NotRequired[str]
    summary: NotRequired[str]
    usage: NotRequired[UsageVariantQtdtqdDict]
