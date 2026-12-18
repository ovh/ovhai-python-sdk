from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.data_sync_spec_direction import DataSyncSpecDirection
from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="DataSyncSpec")


@_attrs_define
class DataSyncSpec:
    """
    Attributes:
        app_id (None | Unset | UUID): associated app id if relevant
        direction (DataSyncSpecDirection | Unset): direction of data synchronisation
        job_id (None | Unset | UUID): associated job id if relevant
        manual (bool | Unset): true if the data sync is started by the user
        volume (None | Unset | UUID): associated app id if relevant
    """

    app_id: None | Unset | UUID = UNSET
    direction: DataSyncSpecDirection | Unset = UNSET
    job_id: None | Unset | UUID = UNSET
    manual: bool | Unset = UNSET
    volume: None | Unset | UUID = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        app_id: None | str | Unset
        if isinstance(self.app_id, Unset):
            app_id = UNSET
        elif isinstance(self.app_id, UUID):
            app_id = str(self.app_id)
        else:
            app_id = self.app_id

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction.value

        job_id: None | str | Unset
        if isinstance(self.job_id, Unset):
            job_id = UNSET
        elif isinstance(self.job_id, UUID):
            job_id = str(self.job_id)
        else:
            job_id = self.job_id

        manual = self.manual

        volume: None | str | Unset
        if isinstance(self.volume, Unset):
            volume = UNSET
        elif isinstance(self.volume, UUID):
            volume = str(self.volume)
        else:
            volume = self.volume

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_id is not UNSET:
            field_dict["appId"] = app_id
        if direction is not UNSET:
            field_dict["direction"] = direction
        if job_id is not UNSET:
            field_dict["jobId"] = job_id
        if manual is not UNSET:
            field_dict["manual"] = manual
        if volume is not UNSET:
            field_dict["volume"] = volume

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_app_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                app_id_type_0 = UUID(data)

                return app_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        app_id = _parse_app_id(d.pop("appId", UNSET))

        _direction = d.pop("direction", UNSET)
        direction: DataSyncSpecDirection | Unset
        if isinstance(_direction, Unset):
            direction = UNSET
        else:
            direction = DataSyncSpecDirection(_direction)

        def _parse_job_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                job_id_type_0 = UUID(data)

                return job_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        job_id = _parse_job_id(d.pop("jobId", UNSET))

        manual = d.pop("manual", UNSET)

        def _parse_volume(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                volume_type_0 = UUID(data)

                return volume_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        volume = _parse_volume(d.pop("volume", UNSET))

        data_sync_spec = cls(
            app_id=app_id,
            direction=direction,
            job_id=job_id,
            manual=manual,
            volume=volume,
        )

        data_sync_spec.additional_properties = d
        return data_sync_spec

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
