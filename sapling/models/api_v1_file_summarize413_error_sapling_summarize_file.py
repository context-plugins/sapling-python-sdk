from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ApiV1FileSummarize413ErrorSaplingSummarizeFile(SdkBaseModel):
    error: Optional[str] = UNSET


class ApiV1FileSummarize413ErrorSaplingSummarizeFileDict(TypedDict):
    error: NotRequired[str]
