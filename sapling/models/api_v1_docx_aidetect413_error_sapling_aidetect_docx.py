from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiV1DocxAidetect413ErrorSaplingAidetectDocx(SdkBaseModel):
    error: Optional[str] = UNSET


class ApiV1DocxAidetect413ErrorSaplingAidetectDocxDict(TypedDict):
    error: NotRequired[str]
