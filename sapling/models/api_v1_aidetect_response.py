from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.low_confidence_reason import LowConfidenceReasonOrStr
from .enums.report_skip_reason import ReportSkipReasonOrStr
from .enums.verdict import VerdictOrStr
from .report_variant_ksczca import ReportVariantKsczca, ReportVariantKsczcaDict
from .result import Result, ResultDict
from .segment import Segment, SegmentDict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1AidetectResponse(SdkBaseModel):
    low_confidence: Optional[bool] = UNSET
    """True when the input is of a kind with a higher false-positive rate; see low_confidence_reasons."""

    low_confidence_reasons: Optional[list[LowConfidenceReasonOrStr]] = UNSET
    """short_text: under 500 characters. list_format: mostly bullet or numbered lines."""

    report: Optional[ReportVariantKsczca] = UNSET
    report_skip_reason: Optional[ReportSkipReasonOrStr] = UNSET
    results: Optional[list[Result]] = UNSET
    """Present only for a batch (``texts``) request: one entry per input text, in input order, each shaped exactly like
    the single-text response."""

    segments: Optional[list[Segment]] = UNSET
    """Contiguous passages of sentences scoring >= 0.5, as character offsets into text, with their length-weighted
    score. Absent when sentence offsets are unavailable."""

    usage: Optional[UsageVariantQtdtqd] = UNSET
    verdict: Optional[VerdictOrStr] = UNSET


class ApiV1AidetectResponseDict(TypedDict):
    low_confidence: NotRequired[bool]
    low_confidence_reasons: NotRequired[list[LowConfidenceReasonOrStr]]
    report: NotRequired[ReportVariantKsczcaDict]
    report_skip_reason: NotRequired[ReportSkipReasonOrStr]
    results: NotRequired[list[ResultDict]]
    segments: NotRequired[list[SegmentDict]]
    usage: NotRequired[UsageVariantQtdtqdDict]
    verdict: NotRequired[VerdictOrStr]
