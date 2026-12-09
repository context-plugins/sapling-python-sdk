from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .active_users import ActiveUsers, ActiveUsersDict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1ReportingApiUserActivityResponse(SdkBaseModel):
    active_users: Optional[ActiveUsers] = UNSET
    edits_accepted: Optional[int] = UNSET
    edits_ignored: Optional[int] = UNSET
    edits_shown: Optional[int] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1ReportingApiUserActivityResponseDict(TypedDict):
    active_users: NotRequired[ActiveUsersDict]
    edits_accepted: NotRequired[int]
    edits_ignored: NotRequired[int]
    edits_shown: NotRequired[int]
    usage: NotRequired[UsageVariantQtdtqdDict]
