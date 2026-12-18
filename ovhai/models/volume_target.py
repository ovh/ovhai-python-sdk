from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_volume_source import DataStoreVolumeSource


T = TypeVar("T", bound="VolumeTarget")


@_attrs_define
class VolumeTarget:
    """
    Attributes:
        target_data_store (DataStoreVolumeSource | None | Unset):
    """

    target_data_store: DataStoreVolumeSource | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.data_store_volume_source import DataStoreVolumeSource

        target_data_store: dict[str, Any] | None | Unset
        if isinstance(self.target_data_store, Unset):
            target_data_store = UNSET
        elif isinstance(self.target_data_store, DataStoreVolumeSource):
            target_data_store = self.target_data_store.to_dict()
        else:
            target_data_store = self.target_data_store

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if target_data_store is not UNSET:
            field_dict["targetDataStore"] = target_data_store

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_volume_source import DataStoreVolumeSource

        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_target_data_store(
            data: object,
        ) -> DataStoreVolumeSource | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                target_data_store_type_1 = DataStoreVolumeSource.from_dict(data)

                return target_data_store_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataStoreVolumeSource | None | Unset, data)

        target_data_store = _parse_target_data_store(d.pop("targetDataStore", UNSET))

        volume_target = cls(
            target_data_store=target_data_store,
        )

        volume_target.additional_properties = d
        return volume_target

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
