from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_store_volume_source import DataStoreVolumeSource
    from ..models.public_git_volume_source import PublicGitVolumeSource
    from ..models.public_swift_volume_source import PublicSwiftVolumeSource
    from ..models.standalone_volume_source import StandaloneVolumeSource
    from ..models.volume_source import VolumeSource
    from ..models.volume_target import VolumeTarget


T = TypeVar("T", bound="UserVolume")


@_attrs_define
class UserVolume:
    """
    Attributes:
        cache (bool | Unset): Cached containers can be reused by other jobs without additional syncing. Containers are
            removed from the cache after a period of inactivity. Unsupported by public git and standalone volumes. Defaults
            to true on supported volumes.
        ceph_cluster_id (None | str | Unset):
        created_at (datetime.datetime | Unset):
        data_store (DataStoreVolumeSource | Unset):
        id (UUID | Unset):
        public_git (PublicGitVolumeSource | Unset):
        public_swift (PublicSwiftVolumeSource | Unset):
        standalone (StandaloneVolumeSource | Unset):
        target_data_store (DataStoreVolumeSource | Unset):
        updated_at (datetime.datetime | Unset):
        volume_source (VolumeSource | Unset):
        volume_target (VolumeTarget | Unset):
    """

    cache: bool | Unset = UNSET
    ceph_cluster_id: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    data_store: DataStoreVolumeSource | Unset = UNSET
    id: UUID | Unset = UNSET
    public_git: PublicGitVolumeSource | Unset = UNSET
    public_swift: PublicSwiftVolumeSource | Unset = UNSET
    standalone: StandaloneVolumeSource | Unset = UNSET
    target_data_store: DataStoreVolumeSource | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    volume_source: VolumeSource | Unset = UNSET
    volume_target: VolumeTarget | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        cache = self.cache

        ceph_cluster_id: None | str | Unset
        if isinstance(self.ceph_cluster_id, Unset):
            ceph_cluster_id = UNSET
        else:
            ceph_cluster_id = self.ceph_cluster_id

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        data_store: dict[str, Any] | Unset = UNSET
        if not isinstance(self.data_store, Unset):
            data_store = self.data_store.to_dict()

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        public_git: dict[str, Any] | Unset = UNSET
        if not isinstance(self.public_git, Unset):
            public_git = self.public_git.to_dict()

        public_swift: dict[str, Any] | Unset = UNSET
        if not isinstance(self.public_swift, Unset):
            public_swift = self.public_swift.to_dict()

        standalone: dict[str, Any] | Unset = UNSET
        if not isinstance(self.standalone, Unset):
            standalone = self.standalone.to_dict()

        target_data_store: dict[str, Any] | Unset = UNSET
        if not isinstance(self.target_data_store, Unset):
            target_data_store = self.target_data_store.to_dict()

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        volume_source: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume_source, Unset):
            volume_source = self.volume_source.to_dict()

        volume_target: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume_target, Unset):
            volume_target = self.volume_target.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if cache is not UNSET:
            field_dict["cache"] = cache
        if ceph_cluster_id is not UNSET:
            field_dict["cephClusterId"] = ceph_cluster_id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if data_store is not UNSET:
            field_dict["dataStore"] = data_store
        if id is not UNSET:
            field_dict["id"] = id
        if public_git is not UNSET:
            field_dict["publicGit"] = public_git
        if public_swift is not UNSET:
            field_dict["publicSwift"] = public_swift
        if standalone is not UNSET:
            field_dict["standalone"] = standalone
        if target_data_store is not UNSET:
            field_dict["targetDataStore"] = target_data_store
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if volume_source is not UNSET:
            field_dict["volumeSource"] = volume_source
        if volume_target is not UNSET:
            field_dict["volumeTarget"] = volume_target

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_store_volume_source import DataStoreVolumeSource
        from ..models.public_git_volume_source import PublicGitVolumeSource
        from ..models.public_swift_volume_source import PublicSwiftVolumeSource
        from ..models.standalone_volume_source import StandaloneVolumeSource
        from ..models.volume_source import VolumeSource
        from ..models.volume_target import VolumeTarget

        d = {k: v for k, v in src_dict.items() if v is not None}
        cache = d.pop("cache", UNSET)

        def _parse_ceph_cluster_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ceph_cluster_id = _parse_ceph_cluster_id(d.pop("cephClusterId", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _data_store = d.pop("dataStore", UNSET)
        data_store: DataStoreVolumeSource | Unset
        if isinstance(_data_store, Unset):
            data_store = UNSET
        else:
            data_store = DataStoreVolumeSource.from_dict(_data_store)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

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

        _target_data_store = d.pop("targetDataStore", UNSET)
        target_data_store: DataStoreVolumeSource | Unset
        if isinstance(_target_data_store, Unset):
            target_data_store = UNSET
        else:
            target_data_store = DataStoreVolumeSource.from_dict(_target_data_store)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        _volume_source = d.pop("volumeSource", UNSET)
        volume_source: VolumeSource | Unset
        if isinstance(_volume_source, Unset):
            volume_source = UNSET
        else:
            volume_source = VolumeSource.from_dict(_volume_source)

        _volume_target = d.pop("volumeTarget", UNSET)
        volume_target: VolumeTarget | Unset
        if isinstance(_volume_target, Unset):
            volume_target = UNSET
        else:
            volume_target = VolumeTarget.from_dict(_volume_target)

        user_volume = cls(
            cache=cache,
            ceph_cluster_id=ceph_cluster_id,
            created_at=created_at,
            data_store=data_store,
            id=id,
            public_git=public_git,
            public_swift=public_swift,
            standalone=standalone,
            target_data_store=target_data_store,
            updated_at=updated_at,
            volume_source=volume_source,
            volume_target=volume_target,
        )

        user_volume.additional_properties = d
        return user_volume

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
