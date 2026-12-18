from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast
from uuid import UUID

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.env import Env
    from ..models.job_spec_labels_type_0 import JobSpecLabelsType0
    from ..models.resources import Resources
    from ..models.volume import Volume


T = TypeVar("T", bound="JobSpec")


@_attrs_define
class JobSpec:
    """
    Attributes:
        command (list[str] | None | Unset): Job command to run Example: ['python3', 'script.py'].
        default_http_port (int | Unset): Default HTTP Port that the url access will listen on Default: 8080. Example:
            8080.
        deletion_requested (bool | Unset):
        env_vars (list[Env] | None | Unset): Environment variables that will be injected into the job
        grpc_port (int | None | Unset): GRPC Port that we want to expose in case workload HTTP & gRPC servers cannot be
            multiplexed to listen on the same port Example: 8081.
        image (str | Unset): Docker image to use in the job Example: ubuntu.
        labels (JobSpecLabelsType0 | None | Unset): some label, used to scope tokens, labels prefixed by 'ovh/' are
            owned by the platform and overridden Example: {'label': 'some-label'}.
        name (None | str | Unset): Job name, generated if not provided Example: funny-ubuntu.
        partner_id (None | Unset | UUID):
        resources (Resources | Unset):
        shutdown (None | str | Unset):
        ssh_public_keys (list[str] | None | Unset): SSH Public to be able to connect through SSH on the job
        timeout (str | Unset): Time in second after the job will shutdown automatically
        timeout_auto_restart (bool | Unset): If set to true, the job will be rescheduled after a timeout Default: False.
        unsecure_http (bool | Unset): true if job api port can be accessed without any authentication token, false
            otherwise Default: False.
        volumes (list[Volume] | None | Unset):
    """

    command: list[str] | None | Unset = UNSET
    default_http_port: int | Unset = 8080
    deletion_requested: bool | Unset = UNSET
    env_vars: list[Env] | None | Unset = UNSET
    grpc_port: int | None | Unset = UNSET
    image: str | Unset = UNSET
    labels: JobSpecLabelsType0 | None | Unset = UNSET
    name: None | str | Unset = UNSET
    partner_id: None | Unset | UUID = UNSET
    resources: Resources | Unset = UNSET
    shutdown: None | str | Unset = UNSET
    ssh_public_keys: list[str] | None | Unset = UNSET
    timeout: str | Unset = UNSET
    timeout_auto_restart: bool | Unset = False
    unsecure_http: bool | Unset = False
    volumes: list[Volume] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.job_spec_labels_type_0 import JobSpecLabelsType0

        command: list[str] | None | Unset
        if isinstance(self.command, Unset):
            command = UNSET
        elif isinstance(self.command, list):
            command = self.command

        else:
            command = self.command

        default_http_port = self.default_http_port

        deletion_requested = self.deletion_requested

        env_vars: list[dict[str, Any]] | None | Unset
        if isinstance(self.env_vars, Unset):
            env_vars = UNSET
        elif isinstance(self.env_vars, list):
            env_vars = []
            for env_vars_type_0_item_data in self.env_vars:
                env_vars_type_0_item = env_vars_type_0_item_data.to_dict()
                env_vars.append(env_vars_type_0_item)

        else:
            env_vars = self.env_vars

        grpc_port: int | None | Unset
        if isinstance(self.grpc_port, Unset):
            grpc_port = UNSET
        else:
            grpc_port = self.grpc_port

        image = self.image

        labels: dict[str, Any] | None | Unset
        if isinstance(self.labels, Unset):
            labels = UNSET
        elif isinstance(self.labels, JobSpecLabelsType0):
            labels = self.labels.to_dict()
        else:
            labels = self.labels

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        partner_id: None | str | Unset
        if isinstance(self.partner_id, Unset):
            partner_id = UNSET
        elif isinstance(self.partner_id, UUID):
            partner_id = str(self.partner_id)
        else:
            partner_id = self.partner_id

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        shutdown: None | str | Unset
        if isinstance(self.shutdown, Unset):
            shutdown = UNSET
        else:
            shutdown = self.shutdown

        ssh_public_keys: list[str] | None | Unset
        if isinstance(self.ssh_public_keys, Unset):
            ssh_public_keys = UNSET
        elif isinstance(self.ssh_public_keys, list):
            ssh_public_keys = self.ssh_public_keys

        else:
            ssh_public_keys = self.ssh_public_keys

        timeout = self.timeout

        timeout_auto_restart = self.timeout_auto_restart

        unsecure_http = self.unsecure_http

        volumes: list[dict[str, Any]] | None | Unset
        if isinstance(self.volumes, Unset):
            volumes = UNSET
        elif isinstance(self.volumes, list):
            volumes = []
            for volumes_type_0_item_data in self.volumes:
                volumes_type_0_item = volumes_type_0_item_data.to_dict()
                volumes.append(volumes_type_0_item)

        else:
            volumes = self.volumes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if command is not UNSET:
            field_dict["command"] = command
        if default_http_port is not UNSET:
            field_dict["defaultHttpPort"] = default_http_port
        if deletion_requested is not UNSET:
            field_dict["deletionRequested"] = deletion_requested
        if env_vars is not UNSET:
            field_dict["envVars"] = env_vars
        if grpc_port is not UNSET:
            field_dict["grpcPort"] = grpc_port
        if image is not UNSET:
            field_dict["image"] = image
        if labels is not UNSET:
            field_dict["labels"] = labels
        if name is not UNSET:
            field_dict["name"] = name
        if partner_id is not UNSET:
            field_dict["partnerId"] = partner_id
        if resources is not UNSET:
            field_dict["resources"] = resources
        if shutdown is not UNSET:
            field_dict["shutdown"] = shutdown
        if ssh_public_keys is not UNSET:
            field_dict["sshPublicKeys"] = ssh_public_keys
        if timeout is not UNSET:
            field_dict["timeout"] = timeout
        if timeout_auto_restart is not UNSET:
            field_dict["timeoutAutoRestart"] = timeout_auto_restart
        if unsecure_http is not UNSET:
            field_dict["unsecureHttp"] = unsecure_http
        if volumes is not UNSET:
            field_dict["volumes"] = volumes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.env import Env
        from ..models.job_spec_labels_type_0 import JobSpecLabelsType0
        from ..models.resources import Resources
        from ..models.volume import Volume

        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_command(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                command_type_0 = cast(list[str], data)

                return command_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        command = _parse_command(d.pop("command", UNSET))

        default_http_port = d.pop("defaultHttpPort", UNSET)

        deletion_requested = d.pop("deletionRequested", UNSET)

        def _parse_env_vars(data: object) -> list[Env] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                env_vars_type_0 = []
                _env_vars_type_0 = data
                for env_vars_type_0_item_data in _env_vars_type_0:
                    env_vars_type_0_item = Env.from_dict(env_vars_type_0_item_data)

                    env_vars_type_0.append(env_vars_type_0_item)

                return env_vars_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Env] | None | Unset, data)

        env_vars = _parse_env_vars(d.pop("envVars", UNSET))

        def _parse_grpc_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        grpc_port = _parse_grpc_port(d.pop("grpcPort", UNSET))

        image = d.pop("image", UNSET)

        def _parse_labels(data: object) -> JobSpecLabelsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                labels_type_0 = JobSpecLabelsType0.from_dict(data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(JobSpecLabelsType0 | None | Unset, data)

        labels = _parse_labels(d.pop("labels", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_partner_id(data: object) -> None | Unset | UUID:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, str):
                    raise TypeError()
                partner_id_type_0 = UUID(data)

                return partner_id_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | Unset | UUID, data)

        partner_id = _parse_partner_id(d.pop("partnerId", UNSET))

        _resources = d.pop("resources", UNSET)
        resources: Resources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = Resources.from_dict(_resources)

        def _parse_shutdown(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        shutdown = _parse_shutdown(d.pop("shutdown", UNSET))

        def _parse_ssh_public_keys(data: object) -> list[str] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                ssh_public_keys_type_0 = cast(list[str], data)

                return ssh_public_keys_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[str] | None | Unset, data)

        ssh_public_keys = _parse_ssh_public_keys(d.pop("sshPublicKeys", UNSET))

        timeout = d.pop("timeout", UNSET)

        timeout_auto_restart = d.pop("timeoutAutoRestart", UNSET)

        unsecure_http = d.pop("unsecureHttp", UNSET)

        def _parse_volumes(data: object) -> list[Volume] | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, list):
                    raise TypeError()
                volumes_type_0 = []
                _volumes_type_0 = data
                for volumes_type_0_item_data in _volumes_type_0:
                    volumes_type_0_item = Volume.from_dict(volumes_type_0_item_data)

                    volumes_type_0.append(volumes_type_0_item)

                return volumes_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(list[Volume] | None | Unset, data)

        volumes = _parse_volumes(d.pop("volumes", UNSET))

        job_spec = cls(
            command=command,
            default_http_port=default_http_port,
            deletion_requested=deletion_requested,
            env_vars=env_vars,
            grpc_port=grpc_port,
            image=image,
            labels=labels,
            name=name,
            partner_id=partner_id,
            resources=resources,
            shutdown=shutdown,
            ssh_public_keys=ssh_public_keys,
            timeout=timeout,
            timeout_auto_restart=timeout_auto_restart,
            unsecure_http=unsecure_http,
            volumes=volumes,
        )

        job_spec.additional_properties = d
        return job_spec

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
