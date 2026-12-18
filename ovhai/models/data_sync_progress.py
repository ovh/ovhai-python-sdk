from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..models.data_sync_progress_direction import DataSyncProgressDirection
from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.info import Info
    from ..models.volume import Volume
    from ..models.volume_status import VolumeStatus


T = TypeVar("T", bound="DataSyncProgress")


@_attrs_define
class DataSyncProgress:
    """
    Attributes:
        app_volume (None | Unset | Volume):
        completed (str | Unset):  Example: 2.
        created_at (datetime.datetime | Unset):
        data_sync_id (UUID | Unset):
        deleted (str | Unset):  Example: 4.
        direction (DataSyncProgressDirection | Unset): direction of data synchronisation
        errors (list[str] | Unset):
        eta (str | Unset): ETA in second. Deprecated Example: 7.
        failed (str | Unset):  Example: 1.
        id (UUID | Unset):
        info (str | Unset):  Example: container@GRA.
        job_volume (None | Unset | Volume):
        notebook_volume (None | Unset | Volume):
        processed (str | Unset):  Example: 1.
        reason (Info | Unset):
        shutdown (None | str | Unset):
        skipped (str | Unset):  Example: 1.
        state (str | Unset):
        total (str | Unset):  Example: 6.
        transferred_bytes (str | Unset):  Example: 7.
        updated_at (datetime.datetime | Unset):
        volume_status (VolumeStatus | Unset):
    """

    app_volume: None | Unset | Volume = UNSET
    completed: str | Unset = UNSET
    created_at: datetime.datetime | Unset = UNSET
    data_sync_id: UUID | Unset = UNSET
    deleted: str | Unset = UNSET
    direction: DataSyncProgressDirection | Unset = UNSET
    errors: list[str] | Unset = UNSET
    eta: str | Unset = UNSET
    failed: str | Unset = UNSET
    id: UUID | Unset = UNSET
    info: str | Unset = UNSET
    job_volume: None | Unset | Volume = UNSET
    notebook_volume: None | Unset | Volume = UNSET
    processed: str | Unset = UNSET
    reason: Info | Unset = UNSET
    shutdown: None | str | Unset = UNSET
    skipped: str | Unset = UNSET
    state: str | Unset = UNSET
    total: str | Unset = UNSET
    transferred_bytes: str | Unset = UNSET
    updated_at: datetime.datetime | Unset = UNSET
    volume_status: VolumeStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.volume import Volume

        app_volume: dict[str, Any] | None | Unset
        if isinstance(self.app_volume, Unset):
            app_volume = UNSET
        elif isinstance(self.app_volume, Volume):
            app_volume = self.app_volume.to_dict()
        else:
            app_volume = self.app_volume

        completed = self.completed

        created_at: str | Unset = UNSET
        if not isinstance(self.created_at, Unset):
            created_at = self.created_at.isoformat()

        data_sync_id: str | Unset = UNSET
        if not isinstance(self.data_sync_id, Unset):
            data_sync_id = str(self.data_sync_id)

        deleted = self.deleted

        direction: str | Unset = UNSET
        if not isinstance(self.direction, Unset):
            direction = self.direction.value

        errors: list[str] | Unset = UNSET
        if not isinstance(self.errors, Unset):
            errors = self.errors

        eta = self.eta

        failed = self.failed

        id: str | Unset = UNSET
        if not isinstance(self.id, Unset):
            id = str(self.id)

        info = self.info

        job_volume: dict[str, Any] | None | Unset
        if isinstance(self.job_volume, Unset):
            job_volume = UNSET
        elif isinstance(self.job_volume, Volume):
            job_volume = self.job_volume.to_dict()
        else:
            job_volume = self.job_volume

        notebook_volume: dict[str, Any] | None | Unset
        if isinstance(self.notebook_volume, Unset):
            notebook_volume = UNSET
        elif isinstance(self.notebook_volume, Volume):
            notebook_volume = self.notebook_volume.to_dict()
        else:
            notebook_volume = self.notebook_volume

        processed = self.processed

        reason: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason.to_dict()

        shutdown: None | str | Unset
        if isinstance(self.shutdown, Unset):
            shutdown = UNSET
        else:
            shutdown = self.shutdown

        skipped = self.skipped

        state = self.state

        total = self.total

        transferred_bytes = self.transferred_bytes

        updated_at: str | Unset = UNSET
        if not isinstance(self.updated_at, Unset):
            updated_at = self.updated_at.isoformat()

        volume_status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.volume_status, Unset):
            volume_status = self.volume_status.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_volume is not UNSET:
            field_dict["appVolume"] = app_volume
        if completed is not UNSET:
            field_dict["completed"] = completed
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if data_sync_id is not UNSET:
            field_dict["dataSyncId"] = data_sync_id
        if deleted is not UNSET:
            field_dict["deleted"] = deleted
        if direction is not UNSET:
            field_dict["direction"] = direction
        if errors is not UNSET:
            field_dict["errors"] = errors
        if eta is not UNSET:
            field_dict["eta"] = eta
        if failed is not UNSET:
            field_dict["failed"] = failed
        if id is not UNSET:
            field_dict["id"] = id
        if info is not UNSET:
            field_dict["info"] = info
        if job_volume is not UNSET:
            field_dict["jobVolume"] = job_volume
        if notebook_volume is not UNSET:
            field_dict["notebookVolume"] = notebook_volume
        if processed is not UNSET:
            field_dict["processed"] = processed
        if reason is not UNSET:
            field_dict["reason"] = reason
        if shutdown is not UNSET:
            field_dict["shutdown"] = shutdown
        if skipped is not UNSET:
            field_dict["skipped"] = skipped
        if state is not UNSET:
            field_dict["state"] = state
        if total is not UNSET:
            field_dict["total"] = total
        if transferred_bytes is not UNSET:
            field_dict["transferredBytes"] = transferred_bytes
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if volume_status is not UNSET:
            field_dict["volumeStatus"] = volume_status

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.info import Info
        from ..models.volume import Volume
        from ..models.volume_status import VolumeStatus

        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_app_volume(data: object) -> None | Unset | Volume:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                app_volume_type_1 = Volume.from_dict(data)

                return app_volume_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Volume, data)

        app_volume = _parse_app_volume(d.pop("appVolume", UNSET))

        completed = d.pop("completed", UNSET)

        _created_at = d.pop("createdAt", UNSET)
        created_at: datetime.datetime | Unset
        if isinstance(_created_at, Unset):
            created_at = UNSET
        else:
            created_at = isoparse(_created_at)

        _data_sync_id = d.pop("dataSyncId", UNSET)
        data_sync_id: UUID | Unset
        if isinstance(_data_sync_id, Unset):
            data_sync_id = UNSET
        else:
            data_sync_id = UUID(_data_sync_id)

        deleted = d.pop("deleted", UNSET)

        _direction = d.pop("direction", UNSET)
        direction: DataSyncProgressDirection | Unset
        if isinstance(_direction, Unset):
            direction = UNSET
        else:
            direction = DataSyncProgressDirection(_direction)

        errors = cast(list[str], d.pop("errors", UNSET))

        eta = d.pop("eta", UNSET)

        failed = d.pop("failed", UNSET)

        _id = d.pop("id", UNSET)
        id: UUID | Unset
        if isinstance(_id, Unset):
            id = UNSET
        else:
            id = UUID(_id)

        info = d.pop("info", UNSET)

        def _parse_job_volume(data: object) -> None | Unset | Volume:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                job_volume_type_1 = Volume.from_dict(data)

                return job_volume_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Volume, data)

        job_volume = _parse_job_volume(d.pop("jobVolume", UNSET))

        def _parse_notebook_volume(data: object) -> None | Unset | Volume:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                notebook_volume_type_1 = Volume.from_dict(data)

                return notebook_volume_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | Volume, data)

        notebook_volume = _parse_notebook_volume(d.pop("notebookVolume", UNSET))

        processed = d.pop("processed", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: Info | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = Info.from_dict(_reason)

        def _parse_shutdown(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shutdown = _parse_shutdown(d.pop("shutdown", UNSET))

        skipped = d.pop("skipped", UNSET)

        state = d.pop("state", UNSET)

        total = d.pop("total", UNSET)

        transferred_bytes = d.pop("transferredBytes", UNSET)

        _updated_at = d.pop("updatedAt", UNSET)
        updated_at: datetime.datetime | Unset
        if isinstance(_updated_at, Unset):
            updated_at = UNSET
        else:
            updated_at = isoparse(_updated_at)

        _volume_status = d.pop("volumeStatus", UNSET)
        volume_status: VolumeStatus | Unset
        if isinstance(_volume_status, Unset):
            volume_status = UNSET
        else:
            volume_status = VolumeStatus.from_dict(_volume_status)

        data_sync_progress = cls(
            app_volume=app_volume,
            completed=completed,
            created_at=created_at,
            data_sync_id=data_sync_id,
            deleted=deleted,
            direction=direction,
            errors=errors,
            eta=eta,
            failed=failed,
            id=id,
            info=info,
            job_volume=job_volume,
            notebook_volume=notebook_volume,
            processed=processed,
            reason=reason,
            shutdown=shutdown,
            skipped=skipped,
            state=state,
            total=total,
            transferred_bytes=transferred_bytes,
            updated_at=updated_at,
            volume_status=volume_status,
        )

        data_sync_progress.additional_properties = d
        return data_sync_progress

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
