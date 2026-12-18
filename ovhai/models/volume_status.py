from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="VolumeStatus")


@_attrs_define
class VolumeStatus:
    """
    Attributes:
        id (UUID | Unset):
        last_pulled_created_at (datetime.datetime | None | Unset):
        last_pushed_created_at (datetime.datetime | None | Unset):
        mount_path (str | Unset): path to mount the data, need to start with a / Example: /workspace/test.
        user_volume_id (UUID | Unset):
    """

    id: UUID | Unset = UNSET
    last_pulled_created_at: datetime.datetime | None | Unset = UNSET
    last_pushed_created_at: datetime.datetime | None | Unset = UNSET
    mount_path: str | Unset = UNSET
    user_volume_id: UUID | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        last_pulled_created_at: None | str | Unset
        if isinstance(self.last_pulled_created_at, Unset):
            last_pulled_created_at = UNSET
        elif isinstance(self.last_pulled_created_at, datetime.datetime):
            last_pulled_created_at = self.last_pulled_created_at.isoformat()
        else:
            last_pulled_created_at = self.last_pulled_created_at

        last_pushed_created_at: None | str | Unset
        if isinstance(self.last_pushed_created_at, Unset):
            last_pushed_created_at = UNSET
        elif isinstance(self.last_pushed_created_at, datetime.datetime):
            last_pushed_created_at = self.last_pushed_created_at.isoformat()
        else:
            last_pushed_created_at = self.last_pushed_created_at

        mount_path = self.mount_path

        user_volume_id: str | Unset = UNSET
        if not isinstance(self.user_volume_id, Unset):
            user_volume_id = str(self.user_volume_id)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if last_pulled_created_at is not UNSET:
            field_dict["lastPulledCreatedAt"] = last_pulled_created_at
        if last_pushed_created_at is not UNSET:
            field_dict["lastPushedCreatedAt"] = last_pushed_created_at
        if mount_path is not UNSET:
            field_dict["mountPath"] = mount_path
        if user_volume_id is not UNSET:
            field_dict["userVolumeId"] = user_volume_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}
        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        def _parse_last_pulled_created_at(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_pulled_created_at_type_0 = isoparse(data)

                return last_pulled_created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_pulled_created_at = _parse_last_pulled_created_at(
            d.pop("lastPulledCreatedAt", UNSET)
        )

        def _parse_last_pushed_created_at(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_pushed_created_at_type_0 = isoparse(data)

                return last_pushed_created_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_pushed_created_at = _parse_last_pushed_created_at(
            d.pop("lastPushedCreatedAt", UNSET)
        )

        mount_path = d.pop("mountPath", UNSET)

        _user_volume_id = d.pop("userVolumeId", UNSET)
        user_volume_id: UUID | Unset
        if isinstance(_user_volume_id, Unset):
            user_volume_id = UNSET
        else:
            user_volume_id = UUID(_user_volume_id)

        volume_status = cls(
            id=id,
            last_pulled_created_at=last_pulled_created_at,
            last_pushed_created_at=last_pushed_created_at,
            mount_path=mount_path,
            user_volume_id=user_volume_id,
        )

        volume_status.additional_properties = d
        return volume_status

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
