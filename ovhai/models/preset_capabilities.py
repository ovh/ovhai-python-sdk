from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.preset_resources import PresetResources


T = TypeVar("T", bound="PresetCapabilities")


@_attrs_define
class PresetCapabilities:
    """
    Attributes:
        exec_ (bool | Unset):
        flavor_types (list[str] | Unset):
        log (bool | Unset):
        resources (PresetResources | Unset):
        ssh (bool | Unset):
        volume (bool | Unset):
    """

    exec_: bool | Unset = UNSET
    flavor_types: list[str] | Unset = UNSET
    log: bool | Unset = UNSET
    resources: PresetResources | Unset = UNSET
    ssh: bool | Unset = UNSET
    volume: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        exec_ = self.exec_

        flavor_types: list[str] | Unset = UNSET
        if not isinstance(self.flavor_types, Unset):
            flavor_types = self.flavor_types

        log = self.log

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        ssh = self.ssh

        volume = self.volume

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if exec_ is not UNSET:
            field_dict["exec"] = exec_
        if flavor_types is not UNSET:
            field_dict["flavorTypes"] = flavor_types
        if log is not UNSET:
            field_dict["log"] = log
        if resources is not UNSET:
            field_dict["resources"] = resources
        if ssh is not UNSET:
            field_dict["ssh"] = ssh
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.preset_resources import PresetResources

        d = {k: v for k, v in src_dict.items() if v is not None}
        exec_ = d.pop("exec", UNSET)

        flavor_types = cast(list[str], d.pop("flavorTypes", UNSET))

        log = d.pop("log", UNSET)

        _resources = d.pop("resources", UNSET)
        resources: PresetResources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = PresetResources.from_dict(_resources)

        ssh = d.pop("ssh", UNSET)

        volume = d.pop("volume", UNSET)

        preset_capabilities = cls(
            exec_=exec_,
            flavor_types=flavor_types,
            log=log,
            resources=resources,
            ssh=ssh,
            volume=volume,
        )

        preset_capabilities.additional_properties = d
        return preset_capabilities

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
