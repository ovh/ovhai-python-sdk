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
    from ..models.volume_source import VolumeSource


T = TypeVar("T", bound="UserVolumeCreate")


@_attrs_define
class UserVolumeCreate:
    """
    Attributes:
        cache (bool | None | Unset): Cached containers can be reused by other jobs without additional syncing.
            Containers are removed from the cache after a period of inactivity. Unsupported by public git and standalone
            volumes. Defaults to true on supported volumes. Example: True.
        data_store (DataStoreVolumeSource | Unset):
        public_git (PublicGitVolumeSource | Unset):
        public_swift (PublicSwiftVolumeSource | Unset):
        standalone (StandaloneVolumeSource | Unset):
        volume_source (VolumeSource | Unset):
    """

    cache: bool | None | Unset = UNSET
    data_store: DataStoreVolumeSource | Unset = UNSET
    public_git: PublicGitVolumeSource | Unset = UNSET
    public_swift: PublicSwiftVolumeSource | Unset = UNSET
    standalone: StandaloneVolumeSource | Unset = UNSET
    volume_source: VolumeSource | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cache: bool | None | Unset
        if isinstance(self.cache, Unset):
            cache = UNSET
        else:
            cache = self.cache

        data_store: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_store, Unset):
            data_store = self.data_store.to_dict()

        public_git: dict[str, Any] | Unset = UNSET
        if not isinstance(self.public_git, Unset):
            public_git = self.public_git.to_dict()

        public_swift: dict[str, Any] | Unset = UNSET
        if not isinstance(self.public_swift, Unset):
            public_swift = self.public_swift.to_dict()

        standalone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.standalone, Unset):
            standalone = self.standalone.to_dict()

        volume_source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume_source, Unset):
            volume_source = self.volume_source.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cache is not UNSET:
            field_dict["cache"] = cache
        if data_store is not UNSET:
            field_dict["dataStore"] = data_store
        if public_git is not UNSET:
            field_dict["publicGit"] = public_git
        if public_swift is not UNSET:
            field_dict["publicSwift"] = public_swift
        if standalone is not UNSET:
            field_dict["standalone"] = standalone
        if volume_source is not UNSET:
            field_dict["volumeSource"] = volume_source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_volume_source import DataStoreVolumeSource
        from ..models.public_git_volume_source import PublicGitVolumeSource
        from ..models.public_swift_volume_source import PublicSwiftVolumeSource
        from ..models.standalone_volume_source import StandaloneVolumeSource
        from ..models.volume_source import VolumeSource

        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_cache(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        cache = _parse_cache(d.pop("cache", UNSET))

        _data_store = d.pop("dataStore", UNSET)
        data_store: DataStoreVolumeSource | Unset
        if isinstance(_data_store, Unset):
            data_store = UNSET
        else:
            data_store = DataStoreVolumeSource.from_dict(_data_store)

        _public_git = d.pop("publicGit", UNSET)
        public_git: PublicGitVolumeSource | Unset
        if isinstance(_public_git, Unset):
            public_git = UNSET
        else:
            public_git = PublicGitVolumeSource.from_dict(_public_git)

        _public_swift = d.pop("publicSwift", UNSET)
        public_swift: PublicSwiftVolumeSource | Unset
        if isinstance(_public_swift, Unset):
            public_swift = UNSET
        else:
            public_swift = PublicSwiftVolumeSource.from_dict(_public_swift)

        _standalone = d.pop("standalone", UNSET)
        standalone: StandaloneVolumeSource | Unset
        if isinstance(_standalone, Unset):
            standalone = UNSET
        else:
            standalone = StandaloneVolumeSource.from_dict(_standalone)

        _volume_source = d.pop("volumeSource", UNSET)
        volume_source: VolumeSource | Unset
        if isinstance(_volume_source, Unset):
            volume_source = UNSET
        else:
            volume_source = VolumeSource.from_dict(_volume_source)

        user_volume_create = cls(
            cache=cache,
            data_store=data_store,
            public_git=public_git,
            public_swift=public_swift,
            standalone=standalone,
            volume_source=volume_source,
        )

        user_volume_create.additional_properties = d
        return user_volume_create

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
