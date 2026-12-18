from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="DataStoreMigrationUpdate")


@_attrs_define
class DataStoreMigrationUpdate:
    """
    Attributes:
        alias (str | Unset):
        container (str | Unset):
        prefix (str | Unset):
        volume_id (UUID | Unset):
    """

    alias: str | Unset = UNSET
    container: str | Unset = UNSET
    prefix: str | Unset = UNSET
    volume_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias = self.alias

        container = self.container

        prefix = self.prefix

        volume_id: str | Unset = UNSET
        if not isinstance(self.volume_id, Unset):
            volume_id = str(self.volume_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alias is not UNSET:
            field_dict["alias"] = alias
        if container is not UNSET:
            field_dict["container"] = container
        if prefix is not UNSET:
            field_dict["prefix"] = prefix
        if volume_id is not UNSET:
            field_dict["volumeId"] = volume_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}
        alias = d.pop("alias", UNSET)

        container = d.pop("container", UNSET)

        prefix = d.pop("prefix", UNSET)

        _volume_id = d.pop("volumeId", UNSET)
        volume_id: UUID | Unset
        if isinstance(_volume_id, Unset):
            volume_id = UNSET
        else:
            volume_id = UUID(_volume_id)

        data_store_migration_update = cls(
            alias=alias,
            container=container,
            prefix=prefix,
            volume_id=volume_id,
        )

        data_store_migration_update.additional_properties = d
        return data_store_migration_update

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
