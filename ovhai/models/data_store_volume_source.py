from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="DataStoreVolumeSource")


@_attrs_define
class DataStoreVolumeSource:
    """
    Attributes:
        alias (str | Unset): Data store alias Example: GRA.
        archive (str | Unset): name of the archive that needs to be save Example: archive.tar.
        container (str | Unset):  Example: container.
        internal (bool | Unset): True if data is stored on OVHcloud AI's internal storage
        prefix (str | Unset): Only objects matching the prefix are uploaded to the file system
    """

    alias: str | Unset = UNSET
    archive: str | Unset = UNSET
    container: str | Unset = UNSET
    internal: bool | Unset = UNSET
    prefix: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias = self.alias

        archive = self.archive

        container = self.container

        internal = self.internal

        prefix = self.prefix

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alias is not UNSET:
            field_dict["alias"] = alias
        if archive is not UNSET:
            field_dict["archive"] = archive
        if container is not UNSET:
            field_dict["container"] = container
        if prefix is not UNSET:
            field_dict["prefix"] = prefix

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}
        alias = d.pop("alias", UNSET)

        archive = d.pop("archive", UNSET)

        container = d.pop("container", UNSET)

        internal = d.pop("internal", UNSET)

        prefix = d.pop("prefix", UNSET)

        data_store_volume_source = cls(
            alias=alias,
            archive=archive,
            container=container,
            internal=internal,
            prefix=prefix,
        )

        data_store_volume_source.additional_properties = d
        return data_store_volume_source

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
