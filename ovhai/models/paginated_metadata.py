from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.metadata_links import MetadataLinks


T = TypeVar("T", bound="PaginatedMetadata")


@_attrs_define
class PaginatedMetadata:
    """
    Attributes:
        current_page (int | Unset):
        filtered_count (int | None | Unset):
        links (MetadataLinks | Unset):
        note (None | str | Unset):
        page_count (int | Unset):
        total (int | Unset):
    """

    current_page: int | Unset = UNSET
    filtered_count: int | None | Unset = UNSET
    links: MetadataLinks | Unset = UNSET
    note: None | str | Unset = UNSET
    page_count: int | Unset = UNSET
    total: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        current_page = self.current_page

        filtered_count: int | None | Unset
        if isinstance(self.filtered_count, Unset):
            filtered_count = UNSET
        else:
            filtered_count = self.filtered_count

        links: dict[str, Any] | Unset = UNSET
        if not isinstance(self.links, Unset):
            links = self.links.to_dict()

        note: None | str | Unset
        if isinstance(self.note, Unset):
            note = UNSET
        else:
            note = self.note

        page_count = self.page_count

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if current_page is not UNSET:
            field_dict["currentPage"] = current_page
        if filtered_count is not UNSET:
            field_dict["filteredCount"] = filtered_count
        if links is not UNSET:
            field_dict["links"] = links
        if note is not UNSET:
            field_dict["note"] = note
        if page_count is not UNSET:
            field_dict["pageCount"] = page_count
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.metadata_links import MetadataLinks

        d = {k: v for k, v in src_dict.items() if v is not None}
        current_page = d.pop("currentPage", UNSET)

        def _parse_filtered_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        filtered_count = _parse_filtered_count(d.pop("filteredCount", UNSET))

        _links = d.pop("links", UNSET)
        links: MetadataLinks | Unset
        if isinstance(_links, Unset):
            links = UNSET
        else:
            links = MetadataLinks.from_dict(_links)

        def _parse_note(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        note = _parse_note(d.pop("note", UNSET))

        page_count = d.pop("pageCount", UNSET)

        total = d.pop("total", UNSET)

        paginated_metadata = cls(
            current_page=current_page,
            filtered_count=filtered_count,
            links=links,
            note=note,
            page_count=page_count,
            total=total,
        )

        paginated_metadata.additional_properties = d
        return paginated_metadata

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
