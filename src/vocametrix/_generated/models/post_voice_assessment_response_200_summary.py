from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PostVoiceAssessmentResponse200Summary")


@_attrs_define
class PostVoiceAssessmentResponse200Summary:
    """object - Key results: avqi, avqi_cpps, jitter_local_percent, shimmer_local_percent, mean_f0_hz, hnr_db, cpp_db, gne,
    h1_h2_db, abi, recording_level_dbfs and recording_quality (Good / Suboptimal / Poor, the held vowel's level; Poor
    means the voice-quality numbers are unreliable), the text fields jitter_severity, shimmer_severity, hnr_severity and
    breathiness (always "Not classified...", or "Undefined" for jitter and shimmer when not computable), cpp_severity
    ("Below reference", "At or above reference" or "Not classified", the comparison with the 14.45 dB sustained /a/
    reference of Murton et al. 2020) and abnormal_flags. abnormal_flags is [{measure, severity}] and can only hold
    {"measure": "cpp", "severity": "Below reference"}; no other measure is flagged. A key is absent when its measure
    failed.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        post_voice_assessment_response_200_summary = cls()

        post_voice_assessment_response_200_summary.additional_properties = d
        return post_voice_assessment_response_200_summary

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
