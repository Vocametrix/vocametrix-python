from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

T = TypeVar("T", bound="GetGemapsExtractResponse200ChunkInfo")


@_attrs_define
class GetGemapsExtractResponse200ChunkInfo:
    """Object describing chunking. Files up to 8 s: `{ total_chunks: 1, current_chunk: 1, start_time: 0, duration: number,
    is_chunked: false }`. Files over 8 s: `{ total_chunks: number, chunk_duration_max: 8, is_chunked: true,
    processing_strategy: "temporal_segmentation" }`; each entry of `chunks` carries its own `chunk_info` `{
    chunk_number, total_chunks, start_time, duration, is_chunked: true }`.

    """

    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = dict(src_dict)
        get_gemaps_extract_response_200_chunk_info = cls()

        get_gemaps_extract_response_200_chunk_info.additional_properties = d
        return get_gemaps_extract_response_200_chunk_info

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
