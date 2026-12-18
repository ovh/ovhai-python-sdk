from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="UpdateNotebookWorkspaceRetentionPolicyRequest")


@_attrs_define
class UpdateNotebookWorkspaceRetentionPolicyRequest:
    """
    Attributes:
        lifetime_eviction_threshold (int | None | Unset): Position in the workspace backup history from which the
            lifetime-based eviction can be applied to a backup
        lifetime_in_days (int | None | Unset): Maximum number of retention days for a given notebook's workspace backups
            which is at or after lifetime_eviction_threshold index in history
        retained_number (int | None | Unset): The number of retained workspace backups for a given notebook
    """

    lifetime_eviction_threshold: int | None | Unset = UNSET
    lifetime_in_days: int | None | Unset = UNSET
    retained_number: int | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        lifetime_eviction_threshold: int | None | Unset
        if isinstance(self.lifetime_eviction_threshold, Unset):
            lifetime_eviction_threshold = UNSET
        else:
            lifetime_eviction_threshold = self.lifetime_eviction_threshold

        lifetime_in_days: int | None | Unset
        if isinstance(self.lifetime_in_days, Unset):
            lifetime_in_days = UNSET
        else:
            lifetime_in_days = self.lifetime_in_days

        retained_number: int | None | Unset
        if isinstance(self.retained_number, Unset):
            retained_number = UNSET
        else:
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

        def _parse_lifetime_eviction_threshold(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lifetime_eviction_threshold = _parse_lifetime_eviction_threshold(
            d.pop("lifetimeEvictionThreshold", UNSET)
        )

        def _parse_lifetime_in_days(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        lifetime_in_days = _parse_lifetime_in_days(d.pop("lifetimeInDays", UNSET))

        def _parse_retained_number(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        retained_number = _parse_retained_number(d.pop("retainedNumber", UNSET))

        update_notebook_workspace_retention_policy_request = cls(
            lifetime_eviction_threshold=lifetime_eviction_threshold,
            lifetime_in_days=lifetime_in_days,
            retained_number=retained_number,
        )

        update_notebook_workspace_retention_policy_request.additional_properties = d
        return update_notebook_workspace_retention_policy_request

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
