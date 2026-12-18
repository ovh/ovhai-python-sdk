from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_deployment_strategy import AppDeploymentStrategy
    from ..models.app_spec_labels_type_0 import AppSpecLabelsType0
    from ..models.env import Env
    from ..models.probe import Probe
    from ..models.resources import Resources
    from ..models.restart_policy import RestartPolicy
    from ..models.scaling_strategy import ScalingStrategy
    from ..models.volume import Volume


T = TypeVar("T", bound="AppSpec")


@_attrs_define
class AppSpec:
    """
    Attributes:
        command (list[str] | None | Unset): App command to run Example: ['python3', 'script.py'].
        default_http_port (int | Unset): Default HTTP Port that the url access will listen on Default: 8080. Example:
            8080.
        deployment_strategy (AppDeploymentStrategy | Unset):
        env_vars (list[Env] | None | Unset): Environment variables that will be injected into the app
        grpc_port (int | None | Unset): GRPC Port that we want to expose in case workload HTTP & gRPC servers cannot be
            multiplexed to listen on the same port Example: 8081.
        image (str | Unset): Docker or capability image to use in the app. App capability images must comply with the
            pattern image-id:version Example: ubuntu:latest.
        labels (AppSpecLabelsType0 | None | Unset): some label, used to scope tokens, labels prefixed by 'ovh/' are
            owned by the platform and overridden Example: {'label': 'some-label'}.
        liveness_probe (Probe | Unset):
        name (None | str | Unset): App name, generated if not provided Example: funny-ubuntu.
        probe (Probe | Unset):
        resources (Resources | Unset):
        restart_on_failure (RestartPolicy | Unset):
        scaling_strategy (ScalingStrategy | Unset):
        unsecure_http (bool | Unset): true if app api port can be accessed without any authentication token, false
            otherwise Default: False.
        volumes (list[Volume] | None | Unset):
    """

    command: list[str] | None | Unset = UNSET
    default_http_port: int | Unset = 8080
    deployment_strategy: AppDeploymentStrategy | Unset = UNSET
    env_vars: list[Env] | None | Unset = UNSET
    grpc_port: int | None | Unset = UNSET
    image: str | Unset = UNSET
    labels: AppSpecLabelsType0 | None | Unset = UNSET
    liveness_probe: Probe | Unset = UNSET
    name: None | str | Unset = UNSET
    probe: Probe | Unset = UNSET
    resources: Resources | Unset = UNSET
    restart_on_failure: RestartPolicy | Unset = UNSET
    scaling_strategy: ScalingStrategy | Unset = UNSET
    unsecure_http: bool | Unset = False
    volumes: list[Volume] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.app_spec_labels_type_0 import AppSpecLabelsType0

        command: list[str] | None | Unset
        if isinstance(self.command, Unset):
            command = UNSET
        elif isinstance(self.command, list):
            command = self.command

        else:
            command = self.command

        default_http_port = self.default_http_port

        deployment_strategy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.deployment_strategy, Unset):
            deployment_strategy = self.deployment_strategy.to_dict()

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
        elif isinstance(self.labels, AppSpecLabelsType0):
            labels = self.labels.to_dict()
        else:
            labels = self.labels

        liveness_probe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.liveness_probe, Unset):
            liveness_probe = self.liveness_probe.to_dict()

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        probe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.probe, Unset):
            probe = self.probe.to_dict()

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        restart_on_failure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.restart_on_failure, Unset):
            restart_on_failure = self.restart_on_failure.to_dict()

        scaling_strategy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.scaling_strategy, Unset):
            scaling_strategy = self.scaling_strategy.to_dict()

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
        if deployment_strategy is not UNSET:
            field_dict["deploymentStrategy"] = deployment_strategy
        if env_vars is not UNSET:
            field_dict["envVars"] = env_vars
        if grpc_port is not UNSET:
            field_dict["grpcPort"] = grpc_port
        if image is not UNSET:
            field_dict["image"] = image
        if labels is not UNSET:
            field_dict["labels"] = labels
        if liveness_probe is not UNSET:
            field_dict["livenessProbe"] = liveness_probe
        if name is not UNSET:
            field_dict["name"] = name
        if probe is not UNSET:
            field_dict["probe"] = probe
        if resources is not UNSET:
            field_dict["resources"] = resources
        if restart_on_failure is not UNSET:
            field_dict["restartOnFailure"] = restart_on_failure
        if scaling_strategy is not UNSET:
            field_dict["scalingStrategy"] = scaling_strategy
        if unsecure_http is not UNSET:
            field_dict["unsecureHttp"] = unsecure_http
        if volumes is not UNSET:
            field_dict["volumes"] = volumes

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_deployment_strategy import AppDeploymentStrategy
        from ..models.app_spec_labels_type_0 import AppSpecLabelsType0
        from ..models.env import Env
        from ..models.probe import Probe
        from ..models.resources import Resources
        from ..models.restart_policy import RestartPolicy
        from ..models.scaling_strategy import ScalingStrategy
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

        _deployment_strategy = d.pop("deploymentStrategy", UNSET)
        deployment_strategy: AppDeploymentStrategy | Unset
        if isinstance(_deployment_strategy, Unset):
            deployment_strategy = UNSET
        else:
            deployment_strategy = AppDeploymentStrategy.from_dict(_deployment_strategy)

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

        def _parse_labels(data: object) -> AppSpecLabelsType0 | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                labels_type_0 = AppSpecLabelsType0.from_dict(data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(AppSpecLabelsType0 | None | Unset, data)

        labels = _parse_labels(d.pop("labels", UNSET))

        _liveness_probe = d.pop("livenessProbe", UNSET)
        liveness_probe: Probe | Unset
        if isinstance(_liveness_probe, Unset):
            liveness_probe = UNSET
        else:
            liveness_probe = Probe.from_dict(_liveness_probe)

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        _probe = d.pop("probe", UNSET)
        probe: Probe | Unset
        if isinstance(_probe, Unset):
            probe = UNSET
        else:
            probe = Probe.from_dict(_probe)

        _resources = d.pop("resources", UNSET)
        resources: Resources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = Resources.from_dict(_resources)

        _restart_on_failure = d.pop("restartOnFailure", UNSET)
        restart_on_failure: RestartPolicy | Unset
        if isinstance(_restart_on_failure, Unset):
            restart_on_failure = UNSET
        else:
            restart_on_failure = RestartPolicy.from_dict(_restart_on_failure)

        _scaling_strategy = d.pop("scalingStrategy", UNSET)
        scaling_strategy: ScalingStrategy | Unset
        if isinstance(_scaling_strategy, Unset):
            scaling_strategy = UNSET
        else:
            scaling_strategy = ScalingStrategy.from_dict(_scaling_strategy)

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

        app_spec = cls(
            command=command,
            default_http_port=default_http_port,
            deployment_strategy=deployment_strategy,
            env_vars=env_vars,
            grpc_port=grpc_port,
            image=image,
            labels=labels,
            liveness_probe=liveness_probe,
            name=name,
            probe=probe,
            resources=resources,
            restart_on_failure=restart_on_failure,
            scaling_strategy=scaling_strategy,
            unsecure_http=unsecure_http,
            volumes=volumes,
        )

        app_spec.additional_properties = d
        return app_spec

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
