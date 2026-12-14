from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiV1FileAidetect400ErrorSaplingAidetectFile(SdkBaseModel):
    error: Optional[str] = UNSET


class ApiV1FileAidetect400ErrorSaplingAidetectFileDict(TypedDict):
    error: NotRequired[str]
