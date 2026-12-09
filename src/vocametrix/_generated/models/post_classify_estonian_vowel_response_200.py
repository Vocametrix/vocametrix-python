from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.post_classify_estonian_vowel_response_200_predictions import (
        PostClassifyEstonianVowelResponse200Predictions,
    )
    from ..models.post_classify_estonian_vowel_response_200_timing_breakdown import (
        PostClassifyEstonianVowelResponse200TimingBreakdown,
    )


T = TypeVar("T", bound="PostClassifyEstonianVowelResponse200")


@_attrs_define
class PostClassifyEstonianVowelResponse200:
    """
    Attributes:
        success (bool | Unset): Boolean, true if the classification succeeded.
        predicted_vowel (str | Unset): Predicted Estonian vowel.
        confidence (str | Unset): Confidence for the predicted vowel (0.0 - 1.0).
        predictions (PostClassifyEstonianVowelResponse200Predictions | Unset): Object mapping each vowel to its
            probability, sorted from most to least likely, e.g. `{ "a": 0.91, "o": 0.04, ... }`.
        num_chunks_analyzed (float | Unset): Number of audio chunks the probabilities were averaged over.
        audio_duration (float | Unset): Approximate audio duration in seconds (number of chunks x 0.064 s).
        model_type (str | Unset): Type of the classification model.
        model_accuracy (str | Unset): Accuracy recorded for the model (null if unknown).
        processing_time_seconds (float | Unset): Server-side processing time in seconds.
        timing_breakdown (PostClassifyEstonianVowelResponse200TimingBreakdown | Unset): Object `{ model_load,
            feature_extraction, inference }`, each in seconds.
    """

    success: bool | Unset = UNSET
    predicted_vowel: str | Unset = UNSET
    confidence: str | Unset = UNSET
    predictions: PostClassifyEstonianVowelResponse200Predictions | Unset = UNSET
    num_chunks_analyzed: float | Unset = UNSET
    audio_duration: float | Unset = UNSET
    model_type: str | Unset = UNSET
    model_accuracy: str | Unset = UNSET
    processing_time_seconds: float | Unset = UNSET
    timing_breakdown: PostClassifyEstonianVowelResponse200TimingBreakdown | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        success = self.success

        predicted_vowel = self.predicted_vowel

        confidence = self.confidence

        predictions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.predictions, Unset):
            predictions = self.predictions.to_dict()

        num_chunks_analyzed = self.num_chunks_analyzed

        audio_duration = self.audio_duration

        model_type = self.model_type

        model_accuracy = self.model_accuracy

        processing_time_seconds = self.processing_time_seconds

        timing_breakdown: dict[str, Any] | Unset = UNSET
        if not isinstance(self.timing_breakdown, Unset):
            timing_breakdown = self.timing_breakdown.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if success is not UNSET:
            field_dict["success"] = success
        if predicted_vowel is not UNSET:
            field_dict["predicted_vowel"] = predicted_vowel
        if confidence is not UNSET:
            field_dict["confidence"] = confidence
        if predictions is not UNSET:
            field_dict["predictions"] = predictions
        if num_chunks_analyzed is not UNSET:
            field_dict["num_chunks_analyzed"] = num_chunks_analyzed
        if audio_duration is not UNSET:
            field_dict["audio_duration"] = audio_duration
        if model_type is not UNSET:
            field_dict["model_type"] = model_type
        if model_accuracy is not UNSET:
            field_dict["model_accuracy"] = model_accuracy
        if processing_time_seconds is not UNSET:
            field_dict["processing_time_seconds"] = processing_time_seconds
        if timing_breakdown is not UNSET:
            field_dict["timing_breakdown"] = timing_breakdown

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.post_classify_estonian_vowel_response_200_predictions import (
            PostClassifyEstonianVowelResponse200Predictions,
        )
        from ..models.post_classify_estonian_vowel_response_200_timing_breakdown import (
            PostClassifyEstonianVowelResponse200TimingBreakdown,
        )

        d = dict(src_dict)
        success = d.pop("success", UNSET)

        predicted_vowel = d.pop("predicted_vowel", UNSET)

        confidence = d.pop("confidence", UNSET)

        _predictions = d.pop("predictions", UNSET)
        predictions: PostClassifyEstonianVowelResponse200Predictions | Unset
        if isinstance(_predictions, Unset):
            predictions = UNSET
        else:
            predictions = PostClassifyEstonianVowelResponse200Predictions.from_dict(_predictions)

        num_chunks_analyzed = d.pop("num_chunks_analyzed", UNSET)

        audio_duration = d.pop("audio_duration", UNSET)

        model_type = d.pop("model_type", UNSET)

        model_accuracy = d.pop("model_accuracy", UNSET)

        processing_time_seconds = d.pop("processing_time_seconds", UNSET)

        _timing_breakdown = d.pop("timing_breakdown", UNSET)
        timing_breakdown: PostClassifyEstonianVowelResponse200TimingBreakdown | Unset
        if isinstance(_timing_breakdown, Unset):
            timing_breakdown = UNSET
        else:
            timing_breakdown = PostClassifyEstonianVowelResponse200TimingBreakdown.from_dict(
                _timing_breakdown
            )

        post_classify_estonian_vowel_response_200 = cls(
            success=success,
            predicted_vowel=predicted_vowel,
            confidence=confidence,
            predictions=predictions,
            num_chunks_analyzed=num_chunks_analyzed,
            audio_duration=audio_duration,
            model_type=model_type,
            model_accuracy=model_accuracy,
            processing_time_seconds=processing_time_seconds,
            timing_breakdown=timing_breakdown,
        )

        post_classify_estonian_vowel_response_200.additional_properties = d
        return post_classify_estonian_vowel_response_200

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
