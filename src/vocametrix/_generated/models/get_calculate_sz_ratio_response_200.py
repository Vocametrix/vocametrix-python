from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetCalculateSzRatioResponse200")


@_attrs_define
class GetCalculateSzRatioResponse200:
    """
    Attributes:
        s_phonation_time (float | Unset): Total sustained /s/ phonation duration in seconds. Example: 18.7
        z_phonation_time (float | Unset): Total sustained /z/ phonation duration in seconds. Example: 19.2
        sz_ratio (float | Unset): S/Z phonation time ratio (primary measure). null when no valid /z/ was found. Example:
            0.97
        s_total_duration (float | Unset): Duration of the /s/ recording in seconds. Example: 21.9
        z_total_duration (float | Unset): Duration of the /z/ recording in seconds. Example: 22.0
        s_efficiency (float | Unset): Percentage of /s/ recording with actual phonation. Example: 85.4
        z_efficiency (float | Unset): Percentage of /z/ recording with actual phonation. Example: 87.2
        s_phonation_segments (float | Unset): Number of continuous /s/ phonation segments. Example: 3
        z_phonation_segments (float | Unset): Number of continuous /z/ phonation segments. Example: 2
        s_longest_segment (float | Unset): /s/ longest continuous segment duration in seconds. Example: 12.5
        z_longest_segment (float | Unset): /z/ longest continuous segment duration in seconds. Example: 15.8
        s_avg_segment_duration (float | Unset): Mean /s/ segment duration in seconds. Example: 6.2
        z_avg_segment_duration (float | Unset): Mean /z/ segment duration in seconds. Example: 9.6
        mean_f0_z (float | Unset): Mean fundamental frequency during /z/ phonation in Hz, null if it cannot be measured.
            Example: 195.8
        f0_std_z (float | Unset): Standard deviation of F0 during /z/ phonation in Hz, null if it cannot be measured.
            Example: 8.3
        f0_note (str | Unset): F0 note: "Mean F0 of /z/ reported, not classified (no validated cutoff to our
            knowledge)", "Invalid F0 values detected" or "No /z/ phonation detected"
        reliability_score (float | Unset): Always null: no reliability score is computed
        adequate_phonation_time (str | Unset): Always null, kept for API compatibility
        adequate_efficiency (str | Unset): Always null, kept for API compatibility
        reliability (str | Unset): Always "Not classified (no validated cutoff to our knowledge)"
        confidence (str | Unset): Always "Not classified (no validated cutoff to our knowledge)"
        patient_age (int | Unset): Patient age in years. Example: 35
        patient_gender (str | Unset): Gender label echoed from the request: "Male", "Female" or "Other/Unknown"
        clinical_context (str | Unset): Context label: "Routine screening", "Post-surgical evaluation", "Voice therapy
            monitoring", "Neurological assessment" or "Presbylaryngis evaluation"
        presbylaryngis_age_threshold (str | Unset): Age used for the age flag: 70 for male, 65 otherwise. Not from a
            cited source
        presbylaryngis_risk (int | Unset): Age flag (0/1), informational only: 1 when the age is at or above
            PRESBYLARYNGIS_AGE_THRESHOLD. To our knowledge, no validated age-specific S/Z cut-off exists. Example: 0
        presbylaryngis_note (str | Unset): Text of the age flag, for example "Age <65 - age flag only, not classified
            (no validated cutoff to our knowledge)"
        normal_threshold_used (str | Unset): The cut-off the ratio is compared with: always 1.4 (Eckel & Boone 1981)
        silence_threshold (int | Unset): Silence threshold used, in dB. Example: -30
        min_voiced_duration (float | Unset): Minimum voiced segment duration used, in seconds. Example: 0.1
        min_voiceless_duration (float | Unset): Minimum voiceless segment duration used, in seconds. Example: 0.1
        edge_padding (float | Unset): Edge padding used, in seconds. Example: 0.05
        pitch_range_min (int | Unset): Lower end of the pitch search range in Hz, set by the gender. Example: 100
        pitch_range_max (int | Unset): Upper end of the pitch search range in Hz, set by the gender. Example: 600
        sz_interpretation (str | Unset): Comparison with the 1.4 cut-off: "Above 1.4", "1.4 or below" or "Cannot
            determine" (no valid ratio)
        clinical_significance (str | Unset): Text for the comparison, citing Eckel & Boone (1981), or "Invalid
            measurement"
        recommendation (str | Unset): Generic text: interpret with the full clinical picture, or repeat the test with
            better recordings when the ratio cannot be determined
        risk_level (str | Unset): "Not classified (no validated cutoff to our knowledge)", or "Cannot assess" when there
            is no valid ratio
        urgency (str | Unset): "Not classified (no validated cutoff to our knowledge)", or "Test needs to be repeated"
            when there is no valid ratio
        context_note (str | Unset): Short note for the clinical context. Example: "General assessment"
        analysis_parameters (str | Unset): Text recap of the parameters used (currently cut at its first colon, so it
            returns "Age"). Use the numeric fields above
    """

    s_phonation_time: float | Unset = UNSET
    z_phonation_time: float | Unset = UNSET
    sz_ratio: float | Unset = UNSET
    s_total_duration: float | Unset = UNSET
    z_total_duration: float | Unset = UNSET
    s_efficiency: float | Unset = UNSET
    z_efficiency: float | Unset = UNSET
    s_phonation_segments: float | Unset = UNSET
    z_phonation_segments: float | Unset = UNSET
    s_longest_segment: float | Unset = UNSET
    z_longest_segment: float | Unset = UNSET
    s_avg_segment_duration: float | Unset = UNSET
    z_avg_segment_duration: float | Unset = UNSET
    mean_f0_z: float | Unset = UNSET
    f0_std_z: float | Unset = UNSET
    f0_note: str | Unset = UNSET
    reliability_score: float | Unset = UNSET
    adequate_phonation_time: str | Unset = UNSET
    adequate_efficiency: str | Unset = UNSET
    reliability: str | Unset = UNSET
    confidence: str | Unset = UNSET
    patient_age: int | Unset = UNSET
    patient_gender: str | Unset = UNSET
    clinical_context: str | Unset = UNSET
    presbylaryngis_age_threshold: str | Unset = UNSET
    presbylaryngis_risk: int | Unset = UNSET
    presbylaryngis_note: str | Unset = UNSET
    normal_threshold_used: str | Unset = UNSET
    silence_threshold: int | Unset = UNSET
    min_voiced_duration: float | Unset = UNSET
    min_voiceless_duration: float | Unset = UNSET
    edge_padding: float | Unset = UNSET
    pitch_range_min: int | Unset = UNSET
    pitch_range_max: int | Unset = UNSET
    sz_interpretation: str | Unset = UNSET
    clinical_significance: str | Unset = UNSET
    recommendation: str | Unset = UNSET
    risk_level: str | Unset = UNSET
    urgency: str | Unset = UNSET
    context_note: str | Unset = UNSET
    analysis_parameters: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        s_phonation_time = self.s_phonation_time

        z_phonation_time = self.z_phonation_time

        sz_ratio = self.sz_ratio

        s_total_duration = self.s_total_duration

        z_total_duration = self.z_total_duration

        s_efficiency = self.s_efficiency

        z_efficiency = self.z_efficiency

        s_phonation_segments = self.s_phonation_segments

        z_phonation_segments = self.z_phonation_segments

        s_longest_segment = self.s_longest_segment

        z_longest_segment = self.z_longest_segment

        s_avg_segment_duration = self.s_avg_segment_duration

        z_avg_segment_duration = self.z_avg_segment_duration

        mean_f0_z = self.mean_f0_z

        f0_std_z = self.f0_std_z

        f0_note = self.f0_note

        reliability_score = self.reliability_score

        adequate_phonation_time = self.adequate_phonation_time

        adequate_efficiency = self.adequate_efficiency

        reliability = self.reliability

        confidence = self.confidence

        patient_age = self.patient_age

        patient_gender = self.patient_gender

        clinical_context = self.clinical_context

        presbylaryngis_age_threshold = self.presbylaryngis_age_threshold

        presbylaryngis_risk = self.presbylaryngis_risk

        presbylaryngis_note = self.presbylaryngis_note

        normal_threshold_used = self.normal_threshold_used

        silence_threshold = self.silence_threshold

        min_voiced_duration = self.min_voiced_duration

        min_voiceless_duration = self.min_voiceless_duration

        edge_padding = self.edge_padding

        pitch_range_min = self.pitch_range_min

        pitch_range_max = self.pitch_range_max

        sz_interpretation = self.sz_interpretation

        clinical_significance = self.clinical_significance

        recommendation = self.recommendation

        risk_level = self.risk_level

        urgency = self.urgency

        context_note = self.context_note

        analysis_parameters = self.analysis_parameters

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if s_phonation_time is not UNSET:
            field_dict["S_PHONATION_TIME"] = s_phonation_time
        if z_phonation_time is not UNSET:
            field_dict["Z_PHONATION_TIME"] = z_phonation_time
        if sz_ratio is not UNSET:
            field_dict["SZ_RATIO"] = sz_ratio
        if s_total_duration is not UNSET:
            field_dict["S_TOTAL_DURATION"] = s_total_duration
        if z_total_duration is not UNSET:
            field_dict["Z_TOTAL_DURATION"] = z_total_duration
        if s_efficiency is not UNSET:
            field_dict["S_EFFICIENCY"] = s_efficiency
        if z_efficiency is not UNSET:
            field_dict["Z_EFFICIENCY"] = z_efficiency
        if s_phonation_segments is not UNSET:
            field_dict["S_PHONATION_SEGMENTS"] = s_phonation_segments
        if z_phonation_segments is not UNSET:
            field_dict["Z_PHONATION_SEGMENTS"] = z_phonation_segments
        if s_longest_segment is not UNSET:
            field_dict["S_LONGEST_SEGMENT"] = s_longest_segment
        if z_longest_segment is not UNSET:
            field_dict["Z_LONGEST_SEGMENT"] = z_longest_segment
        if s_avg_segment_duration is not UNSET:
            field_dict["S_AVG_SEGMENT_DURATION"] = s_avg_segment_duration
        if z_avg_segment_duration is not UNSET:
            field_dict["Z_AVG_SEGMENT_DURATION"] = z_avg_segment_duration
        if mean_f0_z is not UNSET:
            field_dict["MEAN_F0_Z"] = mean_f0_z
        if f0_std_z is not UNSET:
            field_dict["F0_STD_Z"] = f0_std_z
        if f0_note is not UNSET:
            field_dict["F0_NOTE"] = f0_note
        if reliability_score is not UNSET:
            field_dict["RELIABILITY_SCORE"] = reliability_score
        if adequate_phonation_time is not UNSET:
            field_dict["ADEQUATE_PHONATION_TIME"] = adequate_phonation_time
        if adequate_efficiency is not UNSET:
            field_dict["ADEQUATE_EFFICIENCY"] = adequate_efficiency
        if reliability is not UNSET:
            field_dict["RELIABILITY"] = reliability
        if confidence is not UNSET:
            field_dict["CONFIDENCE"] = confidence
        if patient_age is not UNSET:
            field_dict["PATIENT_AGE"] = patient_age
        if patient_gender is not UNSET:
            field_dict["PATIENT_GENDER"] = patient_gender
        if clinical_context is not UNSET:
            field_dict["CLINICAL_CONTEXT"] = clinical_context
        if presbylaryngis_age_threshold is not UNSET:
            field_dict["PRESBYLARYNGIS_AGE_THRESHOLD"] = presbylaryngis_age_threshold
        if presbylaryngis_risk is not UNSET:
            field_dict["PRESBYLARYNGIS_RISK"] = presbylaryngis_risk
        if presbylaryngis_note is not UNSET:
            field_dict["PRESBYLARYNGIS_NOTE"] = presbylaryngis_note
        if normal_threshold_used is not UNSET:
            field_dict["NORMAL_THRESHOLD_USED"] = normal_threshold_used
        if silence_threshold is not UNSET:
            field_dict["SILENCE_THRESHOLD"] = silence_threshold
        if min_voiced_duration is not UNSET:
            field_dict["MIN_VOICED_DURATION"] = min_voiced_duration
        if min_voiceless_duration is not UNSET:
            field_dict["MIN_VOICELESS_DURATION"] = min_voiceless_duration
        if edge_padding is not UNSET:
            field_dict["EDGE_PADDING"] = edge_padding
        if pitch_range_min is not UNSET:
            field_dict["PITCH_RANGE_MIN"] = pitch_range_min
        if pitch_range_max is not UNSET:
            field_dict["PITCH_RANGE_MAX"] = pitch_range_max
        if sz_interpretation is not UNSET:
            field_dict["SZ_INTERPRETATION"] = sz_interpretation
        if clinical_significance is not UNSET:
            field_dict["CLINICAL_SIGNIFICANCE"] = clinical_significance
        if recommendation is not UNSET:
            field_dict["RECOMMENDATION"] = recommendation
        if risk_level is not UNSET:
            field_dict["RISK_LEVEL"] = risk_level
        if urgency is not UNSET:
            field_dict["URGENCY"] = urgency
        if context_note is not UNSET:
            field_dict["CONTEXT_NOTE"] = context_note
        if analysis_parameters is not UNSET:
            field_dict["ANALYSIS_PARAMETERS"] = analysis_parameters

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        s_phonation_time = d.pop("S_PHONATION_TIME", UNSET)

        z_phonation_time = d.pop("Z_PHONATION_TIME", UNSET)

        sz_ratio = d.pop("SZ_RATIO", UNSET)

        s_total_duration = d.pop("S_TOTAL_DURATION", UNSET)

        z_total_duration = d.pop("Z_TOTAL_DURATION", UNSET)

        s_efficiency = d.pop("S_EFFICIENCY", UNSET)

        z_efficiency = d.pop("Z_EFFICIENCY", UNSET)

        s_phonation_segments = d.pop("S_PHONATION_SEGMENTS", UNSET)

        z_phonation_segments = d.pop("Z_PHONATION_SEGMENTS", UNSET)

        s_longest_segment = d.pop("S_LONGEST_SEGMENT", UNSET)

        z_longest_segment = d.pop("Z_LONGEST_SEGMENT", UNSET)

        s_avg_segment_duration = d.pop("S_AVG_SEGMENT_DURATION", UNSET)

        z_avg_segment_duration = d.pop("Z_AVG_SEGMENT_DURATION", UNSET)

        mean_f0_z = d.pop("MEAN_F0_Z", UNSET)

        f0_std_z = d.pop("F0_STD_Z", UNSET)

        f0_note = d.pop("F0_NOTE", UNSET)

        reliability_score = d.pop("RELIABILITY_SCORE", UNSET)

        adequate_phonation_time = d.pop("ADEQUATE_PHONATION_TIME", UNSET)

        adequate_efficiency = d.pop("ADEQUATE_EFFICIENCY", UNSET)

        reliability = d.pop("RELIABILITY", UNSET)

        confidence = d.pop("CONFIDENCE", UNSET)

        patient_age = d.pop("PATIENT_AGE", UNSET)

        patient_gender = d.pop("PATIENT_GENDER", UNSET)

        clinical_context = d.pop("CLINICAL_CONTEXT", UNSET)

        presbylaryngis_age_threshold = d.pop("PRESBYLARYNGIS_AGE_THRESHOLD", UNSET)

        presbylaryngis_risk = d.pop("PRESBYLARYNGIS_RISK", UNSET)

        presbylaryngis_note = d.pop("PRESBYLARYNGIS_NOTE", UNSET)

        normal_threshold_used = d.pop("NORMAL_THRESHOLD_USED", UNSET)

        silence_threshold = d.pop("SILENCE_THRESHOLD", UNSET)

        min_voiced_duration = d.pop("MIN_VOICED_DURATION", UNSET)

        min_voiceless_duration = d.pop("MIN_VOICELESS_DURATION", UNSET)

        edge_padding = d.pop("EDGE_PADDING", UNSET)

        pitch_range_min = d.pop("PITCH_RANGE_MIN", UNSET)

        pitch_range_max = d.pop("PITCH_RANGE_MAX", UNSET)

        sz_interpretation = d.pop("SZ_INTERPRETATION", UNSET)

        clinical_significance = d.pop("CLINICAL_SIGNIFICANCE", UNSET)

        recommendation = d.pop("RECOMMENDATION", UNSET)

        risk_level = d.pop("RISK_LEVEL", UNSET)

        urgency = d.pop("URGENCY", UNSET)

        context_note = d.pop("CONTEXT_NOTE", UNSET)

        analysis_parameters = d.pop("ANALYSIS_PARAMETERS", UNSET)

        get_calculate_sz_ratio_response_200 = cls(
            s_phonation_time=s_phonation_time,
            z_phonation_time=z_phonation_time,
            sz_ratio=sz_ratio,
            s_total_duration=s_total_duration,
            z_total_duration=z_total_duration,
            s_efficiency=s_efficiency,
            z_efficiency=z_efficiency,
            s_phonation_segments=s_phonation_segments,
            z_phonation_segments=z_phonation_segments,
            s_longest_segment=s_longest_segment,
            z_longest_segment=z_longest_segment,
            s_avg_segment_duration=s_avg_segment_duration,
            z_avg_segment_duration=z_avg_segment_duration,
            mean_f0_z=mean_f0_z,
            f0_std_z=f0_std_z,
            f0_note=f0_note,
            reliability_score=reliability_score,
            adequate_phonation_time=adequate_phonation_time,
            adequate_efficiency=adequate_efficiency,
            reliability=reliability,
            confidence=confidence,
            patient_age=patient_age,
            patient_gender=patient_gender,
            clinical_context=clinical_context,
            presbylaryngis_age_threshold=presbylaryngis_age_threshold,
            presbylaryngis_risk=presbylaryngis_risk,
            presbylaryngis_note=presbylaryngis_note,
            normal_threshold_used=normal_threshold_used,
            silence_threshold=silence_threshold,
            min_voiced_duration=min_voiced_duration,
            min_voiceless_duration=min_voiceless_duration,
            edge_padding=edge_padding,
            pitch_range_min=pitch_range_min,
            pitch_range_max=pitch_range_max,
            sz_interpretation=sz_interpretation,
            clinical_significance=clinical_significance,
            recommendation=recommendation,
            risk_level=risk_level,
            urgency=urgency,
            context_note=context_note,
            analysis_parameters=analysis_parameters,
        )

        get_calculate_sz_ratio_response_200.additional_properties = d
        return get_calculate_sz_ratio_response_200

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
