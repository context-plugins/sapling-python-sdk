from __future__ import annotations

from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.low_confidence_reason import LowConfidenceReasonOrStr
from .enums.report_skip_reason import ReportSkipReasonOrStr
from .enums.verdict import VerdictOrStr
from .report_variant_ksczca import ReportVariantKsczca, ReportVariantKsczcaDict
from .segment import Segment, SegmentDict
from .sentence_score import SentenceScore, SentenceScoreDict
from .usage_variant_qtdtqd import UsageVariantQtdtqd, UsageVariantQtdtqdDict


class ApiV1FileAidetectResponse(SdkBaseModel):
    ai_fraction: Optional[float] = UNSET
    """Share (0-1) of the text in sentences scoring >= 0.5; reports partially AI-written documents whose overall score
    stays below 0.5."""

    low_confidence: Optional[bool] = UNSET
    """True when the input is of a kind with a higher false-positive rate; see low_confidence_reasons."""

    low_confidence_reasons: Optional[list[LowConfidenceReasonOrStr]] = UNSET
    """short_text: under 500 characters. list_format: mostly bullet or numbered lines."""

    report: Optional[ReportVariantKsczca] = UNSET
    report_skip_reason: Optional[ReportSkipReasonOrStr] = UNSET
    score: Optional[float] = UNSET
    score_string: Optional[str] = UNSET
    segments: Optional[list[Segment]] = UNSET
    """Contiguous passages of sentences scoring >= 0.5, as character offsets into text, with their length-weighted
    score. Absent when sentence offsets are unavailable."""

    sentence_scores: Optional[list[SentenceScore]] = UNSET
    text: Optional[str] = UNSET
    usage: Optional[UsageVariantQtdtqd] = UNSET
    verdict: Optional[VerdictOrStr] = UNSET
    version: Optional[str] = UNSET


class ApiV1FileAidetectResponseDict(TypedDict):
    ai_fraction: NotRequired[float]
    low_confidence: NotRequired[bool]
    low_confidence_reasons: NotRequired[list[LowConfidenceReasonOrStr]]
    report: NotRequired[ReportVariantKsczcaDict]
    report_skip_reason: NotRequired[ReportSkipReasonOrStr]
    score: NotRequired[float]
    score_string: NotRequired[str]
    segments: NotRequired[list[SegmentDict]]
    sentence_scores: NotRequired[list[SentenceScoreDict]]
    text: NotRequired[str]
    usage: NotRequired[UsageVariantQtdtqdDict]
    verdict: NotRequired[VerdictOrStr]
    version: NotRequired[str]
