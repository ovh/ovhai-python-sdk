from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="NotebookWorkspace")


@_attrs_define
class NotebookWorkspace:
    """
    Attributes:
        storage_free (int | Unset):
        storage_used (int | Unset):
    """

    storage_free: int | Unset = UNSET
    storage_used: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        storage_free = self.storage_free

        storage_used = self.storage_used

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if storage_free is not UNSET:
            field_dict["storageFree"] = storage_free
        if storage_used is not UNSET:
            field_dict["storageUsed"] = storage_used

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}
        storage_free = d.pop("storageFree", UNSET)

        storage_used = d.pop("storageUsed", UNSET)

        notebook_workspace = cls(
            storage_free=storage_free,
            storage_used=storage_used,
        )

        notebook_workspace.additional_properties = d
        return notebook_workspace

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
