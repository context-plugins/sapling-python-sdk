from __future__ import annotations

from typing import Any

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1ReportingApiEndpointUsageResponse(SdkBaseModel):
    data: Optional[dict[str, Any]] = UNSET
    last_updated: Optional[Any] = UNSET
    """ISO timestamp, or null."""

    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1ReportingApiEndpointUsageResponseDict(TypedDict):
    data: NotRequired[dict[str, Any]]
    last_updated: NotRequired[Any]
    usage: NotRequired[UsageVariantQtdtqdDict]
