from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="NotebookWorkspaceBackupRetentionPolicy")


@_attrs_define
class NotebookWorkspaceBackupRetentionPolicy:
    """
    Attributes:
        lifetime_eviction_threshold (int | Unset): Position in the workspace backup history from which the lifetime-
            based eviction can be applied to a backup
        lifetime_in_days (int | Unset): Maximum number of retention days for a given notebook's workspace backups which
            is at or after lifetime_eviction_threshold index in history
        retained_number (int | Unset): The number of retained workspace backups for a given notebook
    """

    lifetime_eviction_threshold: int | Unset = UNSET
    lifetime_in_days: int | Unset = UNSET
    retained_number: int | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lifetime_eviction_threshold = self.lifetime_eviction_threshold

        lifetime_in_days = self.lifetime_in_days

        retained_number = self.retained_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if lifetime_eviction_threshold is not UNSET:
            field_dict["lifetimeEvictionThreshold"] = lifetime_eviction_threshold
        if lifetime_in_days is not UNSET:
            field_dict["lifetimeInDays"] = lifetime_in_days
        if retained_number is not UNSET:
            field_dict["retainedNumber"] = retained_number

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}
        lifetime_eviction_threshold = d.pop("lifetimeEvictionThreshold", UNSET)

        lifetime_in_days = d.pop("lifetimeInDays", UNSET)

        retained_number = d.pop("retainedNumber", UNSET)

        notebook_workspace_backup_retention_policy = cls(
            lifetime_eviction_threshold=lifetime_eviction_threshold,
            lifetime_in_days=lifetime_in_days,
            retained_number=retained_number,
        )

        notebook_workspace_backup_retention_policy.additional_properties = d
        return notebook_workspace_backup_retention_policy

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
