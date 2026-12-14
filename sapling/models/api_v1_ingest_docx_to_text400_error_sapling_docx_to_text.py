from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiV1IngestDocxToText400ErrorSaplingDocxToText(SdkBaseModel):
    error: Optional[str] = UNSET


class ApiV1IngestDocxToText400ErrorSaplingDocxToTextDict(TypedDict):
    error: NotRequired[str]
