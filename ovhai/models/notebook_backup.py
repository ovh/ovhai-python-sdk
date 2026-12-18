from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="NotebookBackup")


@_attrs_define
class NotebookBackup:
    """
    Attributes:
        backup_date (datetime.datetime | None | Unset): date at which the backup was created
        comment (None | str | Unset):
        created_at (datetime.datetime | Unset):
        eviction_date (datetime.datetime | None | Unset): date at which the notebook backup will be evicted/deleted
            according to applicable notebook workspace backup retention policy
        id (UUID | Unset):
        mount_path (str | Unset):
        updated_at (datetime.datetime | Unset):
    """

    backup_date: datetime.datetime | None | Unset = UNSET
    comment: None | str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    eviction_date: datetime.datetime | None | Unset = UNSET
    id: UUID | Unset = UNSET
    mount_path: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        backup_date: None | str | Unset
        if isinstance(self.backup_date, Unset):
            backup_date = UNSET
        elif isinstance(self.backup_date, datetime.datetime):
            backup_date = self.backup_date.isoformat()
        else:
            backup_date = self.backup_date

        comment: None | str | Unset
        if isinstance(self.comment, Unset):
            comment = UNSET
        else:
            comment = self.comment

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        eviction_date: None | str | Unset
        if isinstance(self.eviction_date, Unset):
            eviction_date = UNSET
        elif isinstance(self.eviction_date, datetime.datetime):
            eviction_date = self.eviction_date.isoformat()
        else:
            eviction_date = self.eviction_date

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        mount_path = self.mount_path

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if backup_date is not UNSET:
            field_dict["backupDate"] = backup_date
        if comment is not UNSET:
            field_dict["comment"] = comment
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if eviction_date is not UNSET:
            field_dict["evictionDate"] = eviction_date
        if id is not UNSET:
            field_dict["id"] = id
        if mount_path is not UNSET:
            field_dict["mountPath"] = mount_path
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_backup_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                backup_date_type_0 = isoparse(data)

                return backup_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        backup_date = _parse_backup_date(d.pop("backupDate", UNSET))

        def _parse_comment(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        comment = _parse_comment(d.pop("comment", UNSET))

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        def _parse_eviction_date(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                eviction_date_type_0 = isoparse(data)

                return eviction_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        eviction_date = _parse_eviction_date(d.pop("evictionDate", UNSET))

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        mount_path = d.pop("mountPath", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        notebook_backup = cls(
            backup_date=backup_date,
            comment=comment,
            created_at=created_at,
            eviction_date=eviction_date,
            id=id,
            mount_path=mount_path,
            updated_at=updated_at,
        )

        notebook_backup.additional_properties = d
        return notebook_backup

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
