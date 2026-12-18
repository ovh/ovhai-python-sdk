from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.data_sync import DataSync
    from ..models.info import Info
    from ..models.job_status import JobStatus
    from ..models.notebook_workspace import NotebookWorkspace
    from ..models.volume_status import VolumeStatus


T = TypeVar("T", bound="NotebookStatus")


@_attrs_define
class NotebookStatus:
    """
    Attributes:
        data_sync (list[DataSync] | Unset):
        duration (int | Unset):
        grpc_address (str | Unset):
        info (Info | Unset):
        info_url (str | Unset):
        last_job_status (JobStatus | Unset):
        last_started_at (datetime.datetime | None | Unset):
        last_stopped_at (datetime.datetime | None | Unset):
        monitoring_url (None | str | Unset):
        ssh_url (None | str | Unset): Return ssh host and user to connect Example:
            ssh://00000000-0000-0000-0000-000000000000@gra.training.ai.cloud.ovh.net.
        state (str | Unset):
        url (str | Unset):
        volumes (list[VolumeStatus] | Unset):
        workspace (NotebookWorkspace | Unset):
    """

    data_sync: list[DataSync] | Unset = UNSET
    duration: int | Unset = UNSET
    grpc_address: str | Unset = UNSET
    info: Info | Unset = UNSET
    info_url: str | Unset = UNSET
    last_job_status: JobStatus | Unset = UNSET
    last_started_at: datetime.datetime | None | Unset = UNSET
    last_stopped_at: datetime.datetime | None | Unset = UNSET
    monitoring_url: None | str | Unset = UNSET
    ssh_url: None | str | Unset = UNSET
    state: str | Unset = UNSET
    url: str | Unset = UNSET
    volumes: list[VolumeStatus] | Unset = UNSET
    workspace: NotebookWorkspace | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        data_sync: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data_sync, Unset):
            data_sync = []
            for data_sync_item_data in self.data_sync:
                data_sync_item = data_sync_item_data.to_dict()
                data_sync.append(data_sync_item)

        duration = self.duration

        grpc_address = self.grpc_address

        info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.info, Unset):
            info = self.info.to_dict()

        info_url = self.info_url

        last_job_status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.last_job_status, Unset):
            last_job_status = self.last_job_status.to_dict()

        last_started_at: None | str | Unset
        if isinstance(self.last_started_at, Unset):
            last_started_at = UNSET
        elif isinstance(self.last_started_at, datetime.datetime):
            last_started_at = self.last_started_at.isoformat()
        else:
            last_started_at = self.last_started_at

        last_stopped_at: None | str | Unset
        if isinstance(self.last_stopped_at, Unset):
            last_stopped_at = UNSET
        elif isinstance(self.last_stopped_at, datetime.datetime):
            last_stopped_at = self.last_stopped_at.isoformat()
        else:
            last_stopped_at = self.last_stopped_at

        monitoring_url: None | str | Unset
        if isinstance(self.monitoring_url, Unset):
            monitoring_url = UNSET
        else:
            monitoring_url = self.monitoring_url

        ssh_url: None | str | Unset
        if isinstance(self.ssh_url, Unset):
            ssh_url = UNSET
        else:
            ssh_url = self.ssh_url

        state = self.state

        url = self.url

        volumes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.volumes, Unset):
            volumes = []
            for volumes_item_data in self.volumes:
                volumes_item = volumes_item_data.to_dict()
                volumes.append(volumes_item)

        workspace: dict[str, Any] | Unset = UNSET
        if not isinstance(self.workspace, Unset):
            workspace = self.workspace.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if data_sync is not UNSET:
            field_dict["dataSync"] = data_sync
        if duration is not UNSET:
            field_dict["duration"] = duration
        if grpc_address is not UNSET:
            field_dict["grpcAddress"] = grpc_address
        if info is not UNSET:
            field_dict["info"] = info
        if info_url is not UNSET:
            field_dict["infoUrl"] = info_url
        if last_job_status is not UNSET:
            field_dict["lastJobStatus"] = last_job_status
        if last_started_at is not UNSET:
            field_dict["lastStartedAt"] = last_started_at
        if last_stopped_at is not UNSET:
            field_dict["lastStoppedAt"] = last_stopped_at
        if monitoring_url is not UNSET:
            field_dict["monitoringUrl"] = monitoring_url
        if ssh_url is not UNSET:
            field_dict["sshUrl"] = ssh_url
        if state is not UNSET:
            field_dict["state"] = state
        if url is not UNSET:
            field_dict["url"] = url
        if volumes is not UNSET:
            field_dict["volumes"] = volumes
        if workspace is not UNSET:
            field_dict["workspace"] = workspace

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.data_sync import DataSync
        from ..models.info import Info
        from ..models.job_status import JobStatus
        from ..models.notebook_workspace import NotebookWorkspace
        from ..models.volume_status import VolumeStatus

        d = {k: v for k, v in src_dict.items() if v is not None}
        _data_sync = d.pop("dataSync", UNSET)
        data_sync: list[DataSync] | Unset = UNSET
        if _data_sync is not UNSET:
            data_sync = []
            for data_sync_item_data in _data_sync:
                data_sync_item = DataSync.from_dict(data_sync_item_data)

                data_sync.append(data_sync_item)

        duration = d.pop("duration", UNSET)

        grpc_address = d.pop("grpcAddress", UNSET)

        _info = d.pop("info", UNSET)
        info: Info | Unset
        if isinstance(_info, Unset):
            info = UNSET
        else:
            info = Info.from_dict(_info)

        info_url = d.pop("infoUrl", UNSET)

        _last_job_status = d.pop("lastJobStatus", UNSET)
        last_job_status: JobStatus | Unset
        if isinstance(_last_job_status, Unset):
            last_job_status = UNSET
        else:
            last_job_status = JobStatus.from_dict(_last_job_status)

        def _parse_last_started_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_started_at_type_0 = isoparse(data)

                return last_started_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_started_at = _parse_last_started_at(d.pop("lastStartedAt", UNSET))

        def _parse_last_stopped_at(data: object) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_stopped_at_type_0 = isoparse(data)

                return last_stopped_at_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_stopped_at = _parse_last_stopped_at(d.pop("lastStoppedAt", UNSET))

        def _parse_monitoring_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        monitoring_url = _parse_monitoring_url(d.pop("monitoringUrl", UNSET))

        def _parse_ssh_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        ssh_url = _parse_ssh_url(d.pop("sshUrl", UNSET))

        state = d.pop("state", UNSET)

        url = d.pop("url", UNSET)

        _volumes = d.pop("volumes", UNSET)
        volumes: list[VolumeStatus] | Unset = UNSET
        if _volumes is not UNSET:
            volumes = []
            for volumes_item_data in _volumes:
                volumes_item = VolumeStatus.from_dict(volumes_item_data)

                volumes.append(volumes_item)

        _workspace = d.pop("workspace", UNSET)
        workspace: NotebookWorkspace | Unset
        if isinstance(_workspace, Unset):
            workspace = UNSET
        else:
            workspace = NotebookWorkspace.from_dict(_workspace)

        notebook_status = cls(
            data_sync=data_sync,
            duration=duration,
            grpc_address=grpc_address,
            info=info,
            info_url=info_url,
            last_job_status=last_job_status,
            last_started_at=last_started_at,
            last_stopped_at=last_stopped_at,
            monitoring_url=monitoring_url,
            ssh_url=ssh_url,
            state=state,
            url=url,
            volumes=volumes,
            workspace=workspace,
        )

        notebook_status.additional_properties = d
        return notebook_status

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
