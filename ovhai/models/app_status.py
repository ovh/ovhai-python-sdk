from __future__ import annotations

import datetime
from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from dateutil.parser import isoparse

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_state_history import AppStateHistory
    from ..models.data_sync import DataSync
    from ..models.info import Info
    from ..models.volume_status import VolumeStatus


T = TypeVar("T", bound="AppStatus")


@_attrs_define
class AppStatus:
    """
    Attributes:
        available_replicas (int | Unset):
        data_sync (list[DataSync] | Unset):
        grpc_address (None | str | Unset): Address to reach when you want to access the App's gRPC services Example:
            https://00000000-0000-0000-0000-000000000000.app-grpc.gra.ai.cloud.ovh.net.
        history (list[AppStateHistory] | Unset):
        info (Info | Unset):
        info_url (None | str | Unset): Return the information UI URL about the app Example:
            https://ui.gra.ai.cloud.ovh.net/app/00000000-0000-0000-0000-000000000000.
        internal_service_ip (None | str | Unset): Internal IP address of the app service
        last_transition_date (datetime.datetime | None | Unset):
        monitoring_url (None | str | Unset): Return the monitoring/grafana UI URL about the app Example:
            https://monitoring.gra.ai.cloud.ovh.net/d/app-gpu?var-
            app=00000000-0000-0000-0000-000000000000&from=0000000000000.
        state (str | Unset):
        url (None | str | Unset): App access url Example:
            https://00000000-0000-0000-0000-000000000000.app.gra.ai.cloud.ovh.net.
        volumes (list[VolumeStatus] | Unset):
    """

    available_replicas: int | Unset = UNSET
    data_sync: list[DataSync] | Unset = UNSET
    grpc_address: None | str | Unset = UNSET
    history: list[AppStateHistory] | Unset = UNSET
    info: Info | Unset = UNSET
    info_url: None | str | Unset = UNSET
    internal_service_ip: None | str | Unset = UNSET
    last_transition_date: datetime.datetime | None | Unset = UNSET
    monitoring_url: None | str | Unset = UNSET
    state: str | Unset = UNSET
    url: None | str | Unset = UNSET
    volumes: list[VolumeStatus] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        available_replicas = self.available_replicas

        data_sync: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.data_sync, Unset):
            data_sync = []
            for data_sync_item_data in self.data_sync:
                data_sync_item = data_sync_item_data.to_dict()
                data_sync.append(data_sync_item)

        grpc_address: None | str | Unset
        if isinstance(self.grpc_address, Unset):
            grpc_address = UNSET
        else:
            grpc_address = self.grpc_address

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        info: dict[str, Any] | Unset = UNSET
        if not isinstance(self.info, Unset):
            info = self.info.to_dict()

        info_url: None | str | Unset
        if isinstance(self.info_url, Unset):
            info_url = UNSET
        else:
            info_url = self.info_url

        internal_service_ip: None | str | Unset
        if isinstance(self.internal_service_ip, Unset):
            internal_service_ip = UNSET
        else:
            internal_service_ip = self.internal_service_ip

        last_transition_date: None | str | Unset
        if isinstance(self.last_transition_date, Unset):
            last_transition_date = UNSET
        elif isinstance(self.last_transition_date, datetime.datetime):
            last_transition_date = self.last_transition_date.isoformat()
        else:
            last_transition_date = self.last_transition_date

        monitoring_url: None | str | Unset
        if isinstance(self.monitoring_url, Unset):
            monitoring_url = UNSET
        else:
            monitoring_url = self.monitoring_url

        state = self.state

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        volumes: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.volumes, Unset):
            volumes = []
            for volumes_item_data in self.volumes:
                volumes_item = volumes_item_data.to_dict()
                volumes.append(volumes_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if available_replicas is not UNSET:
            field_dict["availableReplicas"] = available_replicas
        if data_sync is not UNSET:
            field_dict["dataSync"] = data_sync
        if grpc_address is not UNSET:
            field_dict["grpcAddress"] = grpc_address
        if history is not UNSET:
            field_dict["history"] = history
        if info is not UNSET:
            field_dict["info"] = info
        if info_url is not UNSET:
            field_dict["infoUrl"] = info_url
        if internal_service_ip is not UNSET:
            field_dict["internalServiceIp"] = internal_service_ip
        if last_transition_date is not UNSET:
            field_dict["lastTransitionDate"] = last_transition_date
        if monitoring_url is not UNSET:
            field_dict["monitoringUrl"] = monitoring_url
        if state is not UNSET:
            field_dict["state"] = state
        if url is not UNSET:
            field_dict["url"] = url
        if volumes is not UNSET:
            field_dict["volumes"] = volumes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_state_history import AppStateHistory
        from ..models.data_sync import DataSync
        from ..models.info import Info
        from ..models.volume_status import VolumeStatus

        d = {k: v for k, v in src_dict.items() if v is not None}
        available_replicas = d.pop("availableReplicas", UNSET)

        _data_sync = d.pop("dataSync", UNSET)
        data_sync: list[DataSync] | Unset = UNSET
        if _data_sync is not UNSET:
            data_sync = []
            for data_sync_item_data in _data_sync:
                data_sync_item = DataSync.from_dict(data_sync_item_data)

                data_sync.append(data_sync_item)

        def _parse_grpc_address(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        grpc_address = _parse_grpc_address(d.pop("grpcAddress", UNSET))

        _history = d.pop("history", UNSET)
        history: list[AppStateHistory] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = AppStateHistory.from_dict(history_item_data)

                history.append(history_item)

        _info = d.pop("info", UNSET)
        info: Info | Unset
        if isinstance(_info, Unset):
            info = UNSET
        else:
            info = Info.from_dict(_info)

        def _parse_info_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        info_url = _parse_info_url(d.pop("infoUrl", UNSET))

        def _parse_internal_service_ip(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        internal_service_ip = _parse_internal_service_ip(
            d.pop("internalServiceIp", UNSET)
        )

        def _parse_last_transition_date(
            data: object,
        ) -> datetime.datetime | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                last_transition_date_type_0 = isoparse(data)

                return last_transition_date_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(datetime.datetime | None | Unset, data)

        last_transition_date = _parse_last_transition_date(
            d.pop("lastTransitionDate", UNSET)
        )

        def _parse_monitoring_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        monitoring_url = _parse_monitoring_url(d.pop("monitoringUrl", UNSET))

        state = d.pop("state", UNSET)

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        _volumes = d.pop("volumes", UNSET)
        volumes: list[VolumeStatus] | Unset = UNSET
        if _volumes is not UNSET:
            volumes = []
            for volumes_item_data in _volumes:
                volumes_item = VolumeStatus.from_dict(volumes_item_data)

                volumes.append(volumes_item)

        app_status = cls(
            available_replicas=available_replicas,
            data_sync=data_sync,
            grpc_address=grpc_address,
            history=history,
            info=info,
            info_url=info_url,
            internal_service_ip=internal_service_ip,
            last_transition_date=last_transition_date,
            monitoring_url=monitoring_url,
            state=state,
            url=url,
            volumes=volumes,
        )

        app_status.additional_properties = d
        return app_status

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
