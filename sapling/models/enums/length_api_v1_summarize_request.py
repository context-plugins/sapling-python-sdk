from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LengthApiV1SummarizeRequest(str, Enum):
    """Target summary size: "short" (1-2 sentences), "medium" (one paragraph, the default) or "long" (a few short
    paragraphs)."""

    SHORT = "short"
    MEDIUM = "medium"
    LONG = "long"

    __str__ = str.__str__


LengthApiV1SummarizeRequestOrStr: TypeAlias = Annotated[
    LengthApiV1SummarizeRequest | str, open_enum_validator(LengthApiV1SummarizeRequest)
]
