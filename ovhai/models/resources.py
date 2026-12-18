from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="Resources")


@_attrs_define
class Resources:
    """
    Attributes:
        cpu (int | Unset): Count of CPU
        ephemeral_storage (str | Unset): Ephemeral Storage available in the job in bytes Example: 42949672960.
        flavor (str | Unset): id of the flavor you want to use. Full list by running 'ovhai capabilities flavor list'
            Example: ai1-1-gpu.
        flavor_count (int | None | Unset): Number of desired units of the chosen flavor
        gpu (int | Unset): Count of GPU
        gpu_brand (None | str | Unset):  Example: NVIDIA.
        gpu_memory (None | str | Unset): GPU memory in bytes Example: 34359738368.
        gpu_model (None | str | Unset):  Example: Tesla-V100S.
        memory (str | Unset): Memory in bytes Example: 42949672960.
        private_network (str | Unset): private network bandwidth in bytes/per sec Example: 1500000000.
        public_network (str | Unset): public network bandwidth in bytes/per sec Example: 1500000000.
    """

    cpu: int | Unset = UNSET
    ephemeral_storage: str | Unset = UNSET
    flavor: str | Unset = UNSET
    flavor_count: int | None | Unset = UNSET
    gpu: int | Unset = UNSET
    gpu_brand: None | str | Unset = UNSET
    gpu_memory: None | str | Unset = UNSET
    gpu_model: None | str | Unset = UNSET
    memory: str | Unset = UNSET
    private_network: str | Unset = UNSET
    public_network: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cpu = self.cpu

        ephemeral_storage = self.ephemeral_storage

        flavor = self.flavor

        flavor_count: int | None | Unset
        if isinstance(self.flavor_count, Unset):
            flavor_count = UNSET
        else:
            flavor_count = self.flavor_count

        gpu = self.gpu

        gpu_brand: None | str | Unset
        if isinstance(self.gpu_brand, Unset):
            gpu_brand = UNSET
        else:
            gpu_brand = self.gpu_brand

        gpu_memory: None | str | Unset
        if isinstance(self.gpu_memory, Unset):
            gpu_memory = UNSET
        else:
            gpu_memory = self.gpu_memory

        gpu_model: None | str | Unset
        if isinstance(self.gpu_model, Unset):
            gpu_model = UNSET
        else:
            gpu_model = self.gpu_model

        memory = self.memory

        private_network = self.private_network

        public_network = self.public_network

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if ephemeral_storage is not UNSET:
            field_dict["ephemeralStorage"] = ephemeral_storage
        if flavor is not UNSET:
            field_dict["flavor"] = flavor
        if flavor_count is not UNSET:
            field_dict["flavorCount"] = flavor_count
        if gpu is not UNSET:
            field_dict["gpu"] = gpu
        if gpu_brand is not UNSET:
            field_dict["gpuBrand"] = gpu_brand
        if gpu_memory is not UNSET:
            field_dict["gpuMemory"] = gpu_memory
        if gpu_model is not UNSET:
            field_dict["gpuModel"] = gpu_model
        if memory is not UNSET:
            field_dict["memory"] = memory
        if private_network is not UNSET:
            field_dict["privateNetwork"] = private_network
        if public_network is not UNSET:
            field_dict["publicNetwork"] = public_network

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}
        cpu = d.pop("cpu", UNSET)

        ephemeral_storage = d.pop("ephemeralStorage", UNSET)

        flavor = d.pop("flavor", UNSET)

        def _parse_flavor_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        flavor_count = _parse_flavor_count(d.pop("flavorCount", UNSET))

        gpu = d.pop("gpu", UNSET)

        def _parse_gpu_brand(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gpu_brand = _parse_gpu_brand(d.pop("gpuBrand", UNSET))

        def _parse_gpu_memory(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gpu_memory = _parse_gpu_memory(d.pop("gpuMemory", UNSET))

        def _parse_gpu_model(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        gpu_model = _parse_gpu_model(d.pop("gpuModel", UNSET))

        memory = d.pop("memory", UNSET)

        private_network = d.pop("privateNetwork", UNSET)

        public_network = d.pop("publicNetwork", UNSET)

        resources = cls(
            cpu=cpu,
            ephemeral_storage=ephemeral_storage,
            flavor=flavor,
            flavor_count=flavor_count,
            gpu=gpu,
            gpu_brand=gpu_brand,
            gpu_memory=gpu_memory,
            gpu_model=gpu_model,
            memory=memory,
            private_network=private_network,
            public_network=public_network,
        )

        resources.additional_properties = d
        return resources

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
