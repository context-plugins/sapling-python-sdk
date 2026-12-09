from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .custom_mapping import CustomMapping, CustomMappingDict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1CustomMappingResponse(SdkBaseModel):
    custom_mappings: Optional[list[CustomMapping]] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET


class ApiV1CustomMappingResponseDict(TypedDict):
    custom_mappings: NotRequired[list[CustomMappingDict]]
    usage: NotRequired[UsageVariantQtdtqdDict]
