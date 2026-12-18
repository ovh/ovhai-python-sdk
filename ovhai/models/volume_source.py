from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_volume_source import DataStoreVolumeSource
    from ..models.public_git_volume_source import PublicGitVolumeSource
    from ..models.public_swift_volume_source import PublicSwiftVolumeSource
    from ..models.standalone_volume_source import StandaloneVolumeSource


T = TypeVar("T", bound="VolumeSource")


@_attrs_define
class VolumeSource:
    """
    Attributes:
        data_store (DataStoreVolumeSource | None | Unset):
        public_git (None | PublicGitVolumeSource | Unset):
        public_swift (None | PublicSwiftVolumeSource | Unset):
        standalone (None | StandaloneVolumeSource | Unset):
    """

    data_store: DataStoreVolumeSource | None | Unset = UNSET
    public_git: None | PublicGitVolumeSource | Unset = UNSET
    public_swift: None | PublicSwiftVolumeSource | Unset = UNSET
    standalone: None | StandaloneVolumeSource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.data_store_volume_source import DataStoreVolumeSource
        from ..models.public_git_volume_source import PublicGitVolumeSource
        from ..models.public_swift_volume_source import PublicSwiftVolumeSource
        from ..models.standalone_volume_source import StandaloneVolumeSource

        data_store: dict[str, Any] | None | Unset
        if isinstance(self.data_store, Unset):
            data_store = UNSET
        elif isinstance(self.data_store, DataStoreVolumeSource):
            data_store = self.data_store.to_dict()
        else:
            data_store = self.data_store

        public_git: dict[str, Any] | None | Unset
        if isinstance(self.public_git, Unset):
            public_git = UNSET
        elif isinstance(self.public_git, PublicGitVolumeSource):
            public_git = self.public_git.to_dict()
        else:
            public_git = self.public_git

        public_swift: dict[str, Any] | None | Unset
        if isinstance(self.public_swift, Unset):
            public_swift = UNSET
        elif isinstance(self.public_swift, PublicSwiftVolumeSource):
            public_swift = self.public_swift.to_dict()
        else:
            public_swift = self.public_swift

        standalone: dict[str, Any] | None | Unset
        if isinstance(self.standalone, Unset):
            standalone = UNSET
        elif isinstance(self.standalone, StandaloneVolumeSource):
            standalone = self.standalone.to_dict()
        else:
            standalone = self.standalone

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data_store is not UNSET:
            field_dict["dataStore"] = data_store
        if public_git is not UNSET:
            field_dict["publicGit"] = public_git
        if public_swift is not UNSET:
            field_dict["publicSwift"] = public_swift
        if standalone is not UNSET:
            field_dict["standalone"] = standalone

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_volume_source import DataStoreVolumeSource
        from ..models.public_git_volume_source import PublicGitVolumeSource
        from ..models.public_swift_volume_source import PublicSwiftVolumeSource
        from ..models.standalone_volume_source import StandaloneVolumeSource

        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_data_store(data: object) -> DataStoreVolumeSource | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                data_store_type_1 = DataStoreVolumeSource.from_dict(data)

                return data_store_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(DataStoreVolumeSource | None | Unset, data)

        data_store = _parse_data_store(d.pop("dataStore", UNSET))

        def _parse_public_git(data: object) -> None | PublicGitVolumeSource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                public_git_type_1 = PublicGitVolumeSource.from_dict(data)

                return public_git_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PublicGitVolumeSource | Unset, data)

        public_git = _parse_public_git(d.pop("publicGit", UNSET))

        def _parse_public_swift(data: object) -> None | PublicSwiftVolumeSource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                public_swift_type_1 = PublicSwiftVolumeSource.from_dict(data)

                return public_swift_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | PublicSwiftVolumeSource | Unset, data)

        public_swift = _parse_public_swift(d.pop("publicSwift", UNSET))

        def _parse_standalone(data: object) -> None | StandaloneVolumeSource | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                standalone_type_1 = StandaloneVolumeSource.from_dict(data)

                return standalone_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | StandaloneVolumeSource | Unset, data)

        standalone = _parse_standalone(d.pop("standalone", UNSET))

        volume_source = cls(
            data_store=data_store,
            public_git=public_git,
            public_swift=public_swift,
            standalone=standalone,
        )

        volume_source.additional_properties = d
        return volume_source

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
