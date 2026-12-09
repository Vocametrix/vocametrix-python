from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="PostVoiceMetricsInterpreterBodyPraatResults")


@_attrs_define
class PostVoiceMetricsInterpreterBodyPraatResults:
    """Optional. Praat output object. Only these keys are read and added to the metrics: MEAN_F0, F1_MEAN, F2_MEAN,
    F3_MEAN, PATIENT_AGE, PATIENT_GENDER, AGE_GROUP. Other keys are ignored.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        post_voice_metrics_interpreter_body_praat_results = cls()

        post_voice_metrics_interpreter_body_praat_results.additional_properties = d
        return post_voice_metrics_interpreter_body_praat_results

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
