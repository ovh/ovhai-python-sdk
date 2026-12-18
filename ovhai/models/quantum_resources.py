from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="QuantumResources")


@_attrs_define
class QuantumResources:
    """
    Attributes:
        qpu_flavor_id (None | str | Unset): id of the QPU flavor you want to use Example: ovh-qpu-v1.
    """

    qpu_flavor_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        qpu_flavor_id: None | str | Unset
        if isinstance(self.qpu_flavor_id, Unset):
            qpu_flavor_id = UNSET
        else:
            qpu_flavor_id = self.qpu_flavor_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if qpu_flavor_id is not UNSET:
            field_dict["qpuFlavorId"] = qpu_flavor_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_qpu_flavor_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        qpu_flavor_id = _parse_qpu_flavor_id(d.pop("qpuFlavorId", UNSET))

        quantum_resources = cls(
            qpu_flavor_id=qpu_flavor_id,
        )

        quantum_resources.additional_properties = d
        return quantum_resources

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
