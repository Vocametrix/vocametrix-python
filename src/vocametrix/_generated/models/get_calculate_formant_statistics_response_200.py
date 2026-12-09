from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="GetCalculateFormantStatisticsResponse200")


@_attrs_define
class GetCalculateFormantStatisticsResponse200:
    """
    Attributes:
        f1_mean (float | Unset): Mean first formant frequency in Hz. Example: 685.4
        f1_std (float | Unset): F1 standard deviation in Hz. Example: 45.2
        f1_cv (float | Unset): F1 coefficient of variation in %. Example: 6.6
        f1_median (float | Unset): F1 median frequency in Hz. Example: 682.1
        f1_iqr (float | Unset): F1 interquartile range in Hz. Example: 38.7
        f1_range (float | Unset): F1 frequency range in Hz. Example: 142.5
        f2_mean (float | Unset): Mean second formant frequency in Hz. Example: 1247.8
        f2_std (float | Unset): F2 standard deviation in Hz. Example: 78.3
        f2_cv (float | Unset): F2 coefficient of variation in %. Example: 6.3
        f2_median (float | Unset): F2 median frequency in Hz. Example: 1245.6
        f2_iqr (float | Unset): F2 interquartile range in Hz. Example: 65.1
        f2_range (float | Unset): F2 frequency range in Hz. Example: 234.8
        f3_mean (float | Unset): Mean third formant frequency in Hz. Example: 2856.1
        f3_std (float | Unset): F3 standard deviation in Hz. Example: 112.4
        f3_cv (float | Unset): F3 coefficient of variation in %. Example: 3.9
        f3_median (float | Unset): F3 median frequency in Hz. Example: 2851.7
        f3_iqr (float | Unset): F3 interquartile range in Hz. Example: 89.3
        f3_range (float | Unset): F3 frequency range in Hz. Example: 387.2
        f4_mean (float | Unset): Mean fourth formant frequency in Hz. Example: 3847.5
        f4_std (float | Unset): F4 standard deviation in Hz. Example: 145.7
        f4_cv (float | Unset): F4 coefficient of variation in %. Example: 3.8
        f4_median (float | Unset): F4 median frequency in Hz. Example: 3842.9
        f4_iqr (float | Unset): F4 interquartile range in Hz. Example: 123.8
        f4_range (float | Unset): F4 frequency range in Hz. Example: 512.6
        f2_f1_diff (float | Unset): F2-F1 frequency difference in Hz. Example: 562.4
        f3_f2_diff (float | Unset): F3-F2 frequency difference in Hz. Example: 1608.3
        vowel_space_distance (float | Unset): Distance from neutral vowel in Hz. Example: 234.6
        formant_stability_index (float | Unset): Mean coefficient of variation of F1-F3, in %; lower means more stable.
            Example: 5.8
        mean_f0 (float | Unset): Mean fundamental frequency in Hz. Example: 195.8
        gender (str | Unset): Gender label echoed from the request ("Male", "Female" or "Other/Unknown"). Not detected
            from the voice. Example: "Female"
        articulatory_precision (str | Unset): Rule on F1-F3 variability: "High precision", "Moderate precision" or "Low
            precision". Not a diagnosis. Example: "High precision"
        precision_level (str | Unset): Same rule: "Normal", "Mild impairment" or "Significant impairment". Not a
            diagnosis. Example: "Normal"
        vowel_quality (float | Unset): Mean F1 and F2 against the plausibility ranges below: "Good /a/ production for
            <gender>", "Acceptable /a/ production for <gender>" (within 100 Hz of F1 and 200 Hz of F2 ranges) or "Atypical
            /a/ production for <gender> (outside expected ranges)". A note is appended when fewer than 3 voiced frames were
            found
        patient_age (int | Unset): Patient age in years. Example: 35
        patient_gender (str | Unset): Patient gender label echoed from the request. Example: "Female"
        age_group (str | Unset): Age group, context only: "Child/Adolescent (<18)", "Young adult (18-44)", "Middle-aged
            (45-64)" or "Elderly (≥65)"
        speaker_type (str | Unset): Speaker type used for the analysis settings: "male_adult", "female_adult",
            "other_adult", "male_child", "female_child" or "other_child"
        speaker_gender (str | Unset): Gender used for the settings: "male", "female" or "other"
        speaker_age_group (str | Unset): Age group used for the settings: "child" (under 18) or "adult"
        f1_expected_min (int | Unset): Lower bound of the F1 plausibility range in Hz, set by the speaker type. Example:
            250
        f1_expected_max (int | Unset): Upper bound of the F1 plausibility range in Hz. Example: 900
        f2_expected_min (int | Unset): Lower bound of the F2 plausibility range in Hz. Example: 900
        f2_expected_max (int | Unset): Upper bound of the F2 plausibility range in Hz. Example: 3000
        f3_expected_min (int | Unset): Lower bound of the F3 plausibility range in Hz. Example: 1800
        f3_expected_max (int | Unset): Upper bound of the F3 plausibility range in Hz. Example: 3800
    """

    f1_mean: float | Unset = UNSET
    f1_std: float | Unset = UNSET
    f1_cv: float | Unset = UNSET
    f1_median: float | Unset = UNSET
    f1_iqr: float | Unset = UNSET
    f1_range: float | Unset = UNSET
    f2_mean: float | Unset = UNSET
    f2_std: float | Unset = UNSET
    f2_cv: float | Unset = UNSET
    f2_median: float | Unset = UNSET
    f2_iqr: float | Unset = UNSET
    f2_range: float | Unset = UNSET
    f3_mean: float | Unset = UNSET
    f3_std: float | Unset = UNSET
    f3_cv: float | Unset = UNSET
    f3_median: float | Unset = UNSET
    f3_iqr: float | Unset = UNSET
    f3_range: float | Unset = UNSET
    f4_mean: float | Unset = UNSET
    f4_std: float | Unset = UNSET
    f4_cv: float | Unset = UNSET
    f4_median: float | Unset = UNSET
    f4_iqr: float | Unset = UNSET
    f4_range: float | Unset = UNSET
    f2_f1_diff: float | Unset = UNSET
    f3_f2_diff: float | Unset = UNSET
    vowel_space_distance: float | Unset = UNSET
    formant_stability_index: float | Unset = UNSET
    mean_f0: float | Unset = UNSET
    gender: str | Unset = UNSET
    articulatory_precision: str | Unset = UNSET
    precision_level: str | Unset = UNSET
    vowel_quality: float | Unset = UNSET
    patient_age: int | Unset = UNSET
    patient_gender: str | Unset = UNSET
    age_group: str | Unset = UNSET
    speaker_type: str | Unset = UNSET
    speaker_gender: str | Unset = UNSET
    speaker_age_group: str | Unset = UNSET
    f1_expected_min: int | Unset = UNSET
    f1_expected_max: int | Unset = UNSET
    f2_expected_min: int | Unset = UNSET
    f2_expected_max: int | Unset = UNSET
    f3_expected_min: int | Unset = UNSET
    f3_expected_max: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        f1_mean = self.f1_mean

        f1_std = self.f1_std

        f1_cv = self.f1_cv

        f1_median = self.f1_median

        f1_iqr = self.f1_iqr

        f1_range = self.f1_range

        f2_mean = self.f2_mean

        f2_std = self.f2_std

        f2_cv = self.f2_cv

        f2_median = self.f2_median

        f2_iqr = self.f2_iqr

        f2_range = self.f2_range

        f3_mean = self.f3_mean

        f3_std = self.f3_std

        f3_cv = self.f3_cv

        f3_median = self.f3_median

        f3_iqr = self.f3_iqr

        f3_range = self.f3_range

        f4_mean = self.f4_mean

        f4_std = self.f4_std

        f4_cv = self.f4_cv

        f4_median = self.f4_median

        f4_iqr = self.f4_iqr

        f4_range = self.f4_range

        f2_f1_diff = self.f2_f1_diff

        f3_f2_diff = self.f3_f2_diff

        vowel_space_distance = self.vowel_space_distance

        formant_stability_index = self.formant_stability_index

        mean_f0 = self.mean_f0

        gender = self.gender

        articulatory_precision = self.articulatory_precision

        precision_level = self.precision_level

        vowel_quality = self.vowel_quality

        patient_age = self.patient_age

        patient_gender = self.patient_gender

        age_group = self.age_group

        speaker_type = self.speaker_type

        speaker_gender = self.speaker_gender

        speaker_age_group = self.speaker_age_group

        f1_expected_min = self.f1_expected_min

        f1_expected_max = self.f1_expected_max

        f2_expected_min = self.f2_expected_min

        f2_expected_max = self.f2_expected_max

        f3_expected_min = self.f3_expected_min

        f3_expected_max = self.f3_expected_max

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if f1_mean is not UNSET:
            field_dict["F1_MEAN"] = f1_mean
        if f1_std is not UNSET:
            field_dict["F1_STD"] = f1_std
        if f1_cv is not UNSET:
            field_dict["F1_CV"] = f1_cv
        if f1_median is not UNSET:
            field_dict["F1_MEDIAN"] = f1_median
        if f1_iqr is not UNSET:
            field_dict["F1_IQR"] = f1_iqr
        if f1_range is not UNSET:
            field_dict["F1_RANGE"] = f1_range
        if f2_mean is not UNSET:
            field_dict["F2_MEAN"] = f2_mean
        if f2_std is not UNSET:
            field_dict["F2_STD"] = f2_std
        if f2_cv is not UNSET:
            field_dict["F2_CV"] = f2_cv
        if f2_median is not UNSET:
            field_dict["F2_MEDIAN"] = f2_median
        if f2_iqr is not UNSET:
            field_dict["F2_IQR"] = f2_iqr
        if f2_range is not UNSET:
            field_dict["F2_RANGE"] = f2_range
        if f3_mean is not UNSET:
            field_dict["F3_MEAN"] = f3_mean
        if f3_std is not UNSET:
            field_dict["F3_STD"] = f3_std
        if f3_cv is not UNSET:
            field_dict["F3_CV"] = f3_cv
        if f3_median is not UNSET:
            field_dict["F3_MEDIAN"] = f3_median
        if f3_iqr is not UNSET:
            field_dict["F3_IQR"] = f3_iqr
        if f3_range is not UNSET:
            field_dict["F3_RANGE"] = f3_range
        if f4_mean is not UNSET:
            field_dict["F4_MEAN"] = f4_mean
        if f4_std is not UNSET:
            field_dict["F4_STD"] = f4_std
        if f4_cv is not UNSET:
            field_dict["F4_CV"] = f4_cv
        if f4_median is not UNSET:
            field_dict["F4_MEDIAN"] = f4_median
        if f4_iqr is not UNSET:
            field_dict["F4_IQR"] = f4_iqr
        if f4_range is not UNSET:
            field_dict["F4_RANGE"] = f4_range
        if f2_f1_diff is not UNSET:
            field_dict["F2_F1_DIFF"] = f2_f1_diff
        if f3_f2_diff is not UNSET:
            field_dict["F3_F2_DIFF"] = f3_f2_diff
        if vowel_space_distance is not UNSET:
            field_dict["VOWEL_SPACE_DISTANCE"] = vowel_space_distance
        if formant_stability_index is not UNSET:
            field_dict["FORMANT_STABILITY_INDEX"] = formant_stability_index
        if mean_f0 is not UNSET:
            field_dict["MEAN_F0"] = mean_f0
        if gender is not UNSET:
            field_dict["GENDER"] = gender
        if articulatory_precision is not UNSET:
            field_dict["ARTICULATORY_PRECISION"] = articulatory_precision
        if precision_level is not UNSET:
            field_dict["PRECISION_LEVEL"] = precision_level
        if vowel_quality is not UNSET:
            field_dict["VOWEL_QUALITY"] = vowel_quality
        if patient_age is not UNSET:
            field_dict["PATIENT_AGE"] = patient_age
        if patient_gender is not UNSET:
            field_dict["PATIENT_GENDER"] = patient_gender
        if age_group is not UNSET:
            field_dict["AGE_GROUP"] = age_group
        if speaker_type is not UNSET:
            field_dict["SPEAKER_TYPE"] = speaker_type
        if speaker_gender is not UNSET:
            field_dict["SPEAKER_GENDER"] = speaker_gender
        if speaker_age_group is not UNSET:
            field_dict["SPEAKER_AGE_GROUP"] = speaker_age_group
        if f1_expected_min is not UNSET:
            field_dict["F1_EXPECTED_MIN"] = f1_expected_min
        if f1_expected_max is not UNSET:
            field_dict["F1_EXPECTED_MAX"] = f1_expected_max
        if f2_expected_min is not UNSET:
            field_dict["F2_EXPECTED_MIN"] = f2_expected_min
        if f2_expected_max is not UNSET:
            field_dict["F2_EXPECTED_MAX"] = f2_expected_max
        if f3_expected_min is not UNSET:
            field_dict["F3_EXPECTED_MIN"] = f3_expected_min
        if f3_expected_max is not UNSET:
            field_dict["F3_EXPECTED_MAX"] = f3_expected_max

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        f1_mean = d.pop("F1_MEAN", UNSET)

        f1_std = d.pop("F1_STD", UNSET)

        f1_cv = d.pop("F1_CV", UNSET)

        f1_median = d.pop("F1_MEDIAN", UNSET)

        f1_iqr = d.pop("F1_IQR", UNSET)

        f1_range = d.pop("F1_RANGE", UNSET)

        f2_mean = d.pop("F2_MEAN", UNSET)

        f2_std = d.pop("F2_STD", UNSET)

        f2_cv = d.pop("F2_CV", UNSET)

        f2_median = d.pop("F2_MEDIAN", UNSET)

        f2_iqr = d.pop("F2_IQR", UNSET)

        f2_range = d.pop("F2_RANGE", UNSET)

        f3_mean = d.pop("F3_MEAN", UNSET)

        f3_std = d.pop("F3_STD", UNSET)

        f3_cv = d.pop("F3_CV", UNSET)

        f3_median = d.pop("F3_MEDIAN", UNSET)

        f3_iqr = d.pop("F3_IQR", UNSET)

        f3_range = d.pop("F3_RANGE", UNSET)

        f4_mean = d.pop("F4_MEAN", UNSET)

        f4_std = d.pop("F4_STD", UNSET)

        f4_cv = d.pop("F4_CV", UNSET)

        f4_median = d.pop("F4_MEDIAN", UNSET)

        f4_iqr = d.pop("F4_IQR", UNSET)

        f4_range = d.pop("F4_RANGE", UNSET)

        f2_f1_diff = d.pop("F2_F1_DIFF", UNSET)

        f3_f2_diff = d.pop("F3_F2_DIFF", UNSET)

        vowel_space_distance = d.pop("VOWEL_SPACE_DISTANCE", UNSET)

        formant_stability_index = d.pop("FORMANT_STABILITY_INDEX", UNSET)

        mean_f0 = d.pop("MEAN_F0", UNSET)

        gender = d.pop("GENDER", UNSET)

        articulatory_precision = d.pop("ARTICULATORY_PRECISION", UNSET)

        precision_level = d.pop("PRECISION_LEVEL", UNSET)

        vowel_quality = d.pop("VOWEL_QUALITY", UNSET)

        patient_age = d.pop("PATIENT_AGE", UNSET)

        patient_gender = d.pop("PATIENT_GENDER", UNSET)

        age_group = d.pop("AGE_GROUP", UNSET)

        speaker_type = d.pop("SPEAKER_TYPE", UNSET)

        speaker_gender = d.pop("SPEAKER_GENDER", UNSET)

        speaker_age_group = d.pop("SPEAKER_AGE_GROUP", UNSET)

        f1_expected_min = d.pop("F1_EXPECTED_MIN", UNSET)

        f1_expected_max = d.pop("F1_EXPECTED_MAX", UNSET)

        f2_expected_min = d.pop("F2_EXPECTED_MIN", UNSET)

        f2_expected_max = d.pop("F2_EXPECTED_MAX", UNSET)

        f3_expected_min = d.pop("F3_EXPECTED_MIN", UNSET)

        f3_expected_max = d.pop("F3_EXPECTED_MAX", UNSET)

        get_calculate_formant_statistics_response_200 = cls(
            f1_mean=f1_mean,
            f1_std=f1_std,
            f1_cv=f1_cv,
            f1_median=f1_median,
            f1_iqr=f1_iqr,
            f1_range=f1_range,
            f2_mean=f2_mean,
            f2_std=f2_std,
            f2_cv=f2_cv,
            f2_median=f2_median,
            f2_iqr=f2_iqr,
            f2_range=f2_range,
            f3_mean=f3_mean,
            f3_std=f3_std,
            f3_cv=f3_cv,
            f3_median=f3_median,
            f3_iqr=f3_iqr,
            f3_range=f3_range,
            f4_mean=f4_mean,
            f4_std=f4_std,
            f4_cv=f4_cv,
            f4_median=f4_median,
            f4_iqr=f4_iqr,
            f4_range=f4_range,
            f2_f1_diff=f2_f1_diff,
            f3_f2_diff=f3_f2_diff,
            vowel_space_distance=vowel_space_distance,
            formant_stability_index=formant_stability_index,
            mean_f0=mean_f0,
            gender=gender,
            articulatory_precision=articulatory_precision,
            precision_level=precision_level,
            vowel_quality=vowel_quality,
            patient_age=patient_age,
            patient_gender=patient_gender,
            age_group=age_group,
            speaker_type=speaker_type,
            speaker_gender=speaker_gender,
            speaker_age_group=speaker_age_group,
            f1_expected_min=f1_expected_min,
            f1_expected_max=f1_expected_max,
            f2_expected_min=f2_expected_min,
            f2_expected_max=f2_expected_max,
            f3_expected_min=f3_expected_min,
            f3_expected_max=f3_expected_max,
        )

        get_calculate_formant_statistics_response_200.additional_properties = d
        return get_calculate_formant_statistics_response_200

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
