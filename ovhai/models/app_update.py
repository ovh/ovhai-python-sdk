from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_deployment_strategy import AppDeploymentStrategy
    from ..models.env_update import EnvUpdate
    from ..models.probe import Probe
    from ..models.restart_policy import RestartPolicy


T = TypeVar("T", bound="AppUpdate")


@_attrs_define
class AppUpdate:
    """
    Attributes:
        command (list[str] | Unset):
        cpu (int | None | Unset):
        default_http_port (int | None | Unset): Number of the port to access
        deployment_strategy (AppDeploymentStrategy | Unset):
        env_vars (list[EnvUpdate] | Unset):
        flavor (None | str | Unset):
        flavor_count (int | None | Unset): Number of desired units of the chosen flavor
        gpu (int | None | Unset):
        grpc_port (int | None | Unset): GRPC Port that we want to expose in case workload HTTP & gRPC servers cannot be
            multiplexed to listen on the same port Example: 8081.
        liveness_probe (Probe | Unset):
        probe (Probe | Unset):
        reset_command (bool | None | Unset):
        restart_on_failure (RestartPolicy | Unset):
        url (None | str | Unset): URL of the new Docker image
    """

    command: list[str] | Unset = UNSET
    cpu: int | None | Unset = UNSET
    default_http_port: int | None | Unset = UNSET
    deployment_strategy: AppDeploymentStrategy | Unset = UNSET
    env_vars: list[EnvUpdate] | Unset = UNSET
    flavor: None | str | Unset = UNSET
    flavor_count: int | None | Unset = UNSET
    gpu: int | None | Unset = UNSET
    grpc_port: int | None | Unset = UNSET
    liveness_probe: Probe | Unset = UNSET
    probe: Probe | Unset = UNSET
    reset_command: bool | None | Unset = UNSET
    restart_on_failure: RestartPolicy | Unset = UNSET
    url: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        command: list[str] | Unset = UNSET
        if not isinstance(self.command, Unset):
            command = self.command

        cpu: int | None | Unset
        if isinstance(self.cpu, Unset):
            cpu = UNSET
        else:
            cpu = self.cpu

        default_http_port: int | None | Unset
        if isinstance(self.default_http_port, Unset):
            default_http_port = UNSET
        else:
            default_http_port = self.default_http_port

        deployment_strategy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deployment_strategy, Unset):
            deployment_strategy = self.deployment_strategy.to_dict()

        env_vars: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.env_vars, Unset):
            env_vars = []
            for env_vars_item_data in self.env_vars:
                env_vars_item = env_vars_item_data.to_dict()
                env_vars.append(env_vars_item)

        flavor: None | str | Unset
        if isinstance(self.flavor, Unset):
            flavor = UNSET
        else:
            flavor = self.flavor

        flavor_count: int | None | Unset
        if isinstance(self.flavor_count, Unset):
            flavor_count = UNSET
        else:
            flavor_count = self.flavor_count

        gpu: int | None | Unset
        if isinstance(self.gpu, Unset):
            gpu = UNSET
        else:
            gpu = self.gpu

        grpc_port: int | None | Unset
        if isinstance(self.grpc_port, Unset):
            grpc_port = UNSET
        else:
            grpc_port = self.grpc_port

        liveness_probe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.liveness_probe, Unset):
            liveness_probe = self.liveness_probe.to_dict()

        probe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.probe, Unset):
            probe = self.probe.to_dict()

        reset_command: bool | None | Unset
        if isinstance(self.reset_command, Unset):
            reset_command = UNSET
        else:
            reset_command = self.reset_command

        restart_on_failure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.restart_on_failure, Unset):
            restart_on_failure = self.restart_on_failure.to_dict()

        url: None | str | Unset
        if isinstance(self.url, Unset):
            url = UNSET
        else:
            url = self.url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if command is not UNSET:
            field_dict["command"] = command
        if cpu is not UNSET:
            field_dict["cpu"] = cpu
        if default_http_port is not UNSET:
            field_dict["defaultHttpPort"] = default_http_port
        if deployment_strategy is not UNSET:
            field_dict["deploymentStrategy"] = deployment_strategy
        if env_vars is not UNSET:
            field_dict["envVars"] = env_vars
        if flavor is not UNSET:
            field_dict["flavor"] = flavor
        if flavor_count is not UNSET:
            field_dict["flavorCount"] = flavor_count
        if gpu is not UNSET:
            field_dict["gpu"] = gpu
        if grpc_port is not UNSET:
            field_dict["grpcPort"] = grpc_port
        if liveness_probe is not UNSET:
            field_dict["livenessProbe"] = liveness_probe
        if probe is not UNSET:
            field_dict["probe"] = probe
        if reset_command is not UNSET:
            field_dict["resetCommand"] = reset_command
        if restart_on_failure is not UNSET:
            field_dict["restartOnFailure"] = restart_on_failure
        if url is not UNSET:
            field_dict["url"] = url

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_deployment_strategy import AppDeploymentStrategy
        from ..models.env_update import EnvUpdate
        from ..models.probe import Probe
        from ..models.restart_policy import RestartPolicy

        d = {k: v for k, v in src_dict.items() if v is not None}
        command = cast(list[str], d.pop("command", UNSET))

        def _parse_cpu(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        cpu = _parse_cpu(d.pop("cpu", UNSET))

        def _parse_default_http_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        default_http_port = _parse_default_http_port(d.pop("defaultHttpPort", UNSET))

        _deployment_strategy = d.pop("deploymentStrategy", UNSET)
        deployment_strategy: AppDeploymentStrategy | Unset
        if isinstance(_deployment_strategy, Unset):
            deployment_strategy = UNSET
        else:
            deployment_strategy = AppDeploymentStrategy.from_dict(_deployment_strategy)

        _env_vars = d.pop("envVars", UNSET)
        env_vars: list[EnvUpdate] | Unset = UNSET
        if _env_vars is not UNSET:
            env_vars = []
            for env_vars_item_data in _env_vars:
                env_vars_item = EnvUpdate.from_dict(env_vars_item_data)

                env_vars.append(env_vars_item)

        def _parse_flavor(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        flavor = _parse_flavor(d.pop("flavor", UNSET))

        def _parse_flavor_count(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        flavor_count = _parse_flavor_count(d.pop("flavorCount", UNSET))

        def _parse_gpu(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        gpu = _parse_gpu(d.pop("gpu", UNSET))

        def _parse_grpc_port(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        grpc_port = _parse_grpc_port(d.pop("grpcPort", UNSET))

        _liveness_probe = d.pop("livenessProbe", UNSET)
        liveness_probe: Probe | Unset
        if isinstance(_liveness_probe, Unset):
            liveness_probe = UNSET
        else:
            liveness_probe = Probe.from_dict(_liveness_probe)

        _probe = d.pop("probe", UNSET)
        probe: Probe | Unset
        if isinstance(_probe, Unset):
            probe = UNSET
        else:
            probe = Probe.from_dict(_probe)

        def _parse_reset_command(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        reset_command = _parse_reset_command(d.pop("resetCommand", UNSET))

        _restart_on_failure = d.pop("restartOnFailure", UNSET)
        restart_on_failure: RestartPolicy | Unset
        if isinstance(_restart_on_failure, Unset):
            restart_on_failure = UNSET
        else:
            restart_on_failure = RestartPolicy.from_dict(_restart_on_failure)

        def _parse_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        url = _parse_url(d.pop("url", UNSET))

        app_update = cls(
            command=command,
            cpu=cpu,
            default_http_port=default_http_port,
            deployment_strategy=deployment_strategy,
            env_vars=env_vars,
            flavor=flavor,
            flavor_count=flavor_count,
            gpu=gpu,
            grpc_port=grpc_port,
            liveness_probe=liveness_probe,
            probe=probe,
            reset_command=reset_command,
            restart_on_failure=restart_on_failure,
            url=url,
        )

        app_update.additional_properties = d
        return app_update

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
