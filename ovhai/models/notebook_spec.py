from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.env import Env
    from ..models.notebook_env import NotebookEnv
    from ..models.notebook_spec_labels_type_0 import NotebookSpecLabelsType0
    from ..models.quantum_resources import QuantumResources
    from ..models.resources import Resources
    from ..models.volume import Volume


T = TypeVar("T", bound="NotebookSpec")


@_attrs_define
class NotebookSpec:
    """
    Attributes:
        env (NotebookEnv | Unset):
        env_vars (list[Env] | None | Unset): Environment variables that will be injected into the notebook
        labels (None | NotebookSpecLabelsType0 | Unset): some label, used to scope tokens, labels prefixed by 'ovh/' are
            owned by the platform and overridden Example: {'label': 'some-label'}.
        name (str | Unset): Notebook name (generated if not provided) Example: jupyterlab-inspiring.
        quantum_resources (QuantumResources | Unset):
        resources (Resources | Unset):
        ssh_public_keys (list[str] | None | Unset): SSH Public keys allowed to SSH into the notebook
        timeout_auto_restart (bool | None | Unset): Auto restart notebook on timeout
        unsecure_http (bool | Unset): true if notebook api port can be accessed without any authentication token, false
            otherwise
        volumes (list[Volume] | None | Unset):
    """

    env: NotebookEnv | Unset = UNSET
    env_vars: list[Env] | None | Unset = UNSET
    labels: None | NotebookSpecLabelsType0 | Unset = UNSET
    name: str | Unset = UNSET
    quantum_resources: QuantumResources | Unset = UNSET
    resources: Resources | Unset = UNSET
    ssh_public_keys: list[str] | None | Unset = UNSET
    timeout_auto_restart: bool | None | Unset = UNSET
    unsecure_http: bool | Unset = UNSET
    volumes: list[Volume] | None | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.notebook_spec_labels_type_0 import NotebookSpecLabelsType0

        env: dict[str, Any] | Unset = UNSET
        if not isinstance(self.env, Unset):
            env = self.env.to_dict()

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

        labels: dict[str, Any] | None | Unset
        if isinstance(self.labels, Unset):
            labels = UNSET
        elif isinstance(self.labels, NotebookSpecLabelsType0):
            labels = self.labels.to_dict()
        else:
            labels = self.labels

        name = self.name

        quantum_resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quantum_resources, Unset):
            quantum_resources = self.quantum_resources.to_dict()

        resources: dict[str, Any] | Unset = UNSET
        if not isinstance(self.resources, Unset):
            resources = self.resources.to_dict()

        ssh_public_keys: list[str] | None | Unset
        if isinstance(self.ssh_public_keys, Unset):
            ssh_public_keys = UNSET
        elif isinstance(self.ssh_public_keys, list):
            ssh_public_keys = self.ssh_public_keys

        else:
            ssh_public_keys = self.ssh_public_keys

        timeout_auto_restart: bool | None | Unset
        if isinstance(self.timeout_auto_restart, Unset):
            timeout_auto_restart = UNSET
        else:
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
        if env is not UNSET:
            field_dict["env"] = env
        if env_vars is not UNSET:
            field_dict["envVars"] = env_vars
        if labels is not UNSET:
            field_dict["labels"] = labels
        if name is not UNSET:
            field_dict["name"] = name
        if quantum_resources is not UNSET:
            field_dict["quantumResources"] = quantum_resources
        if resources is not UNSET:
            field_dict["resources"] = resources
        if ssh_public_keys is not UNSET:
            field_dict["sshPublicKeys"] = ssh_public_keys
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
        from ..models.notebook_env import NotebookEnv
        from ..models.notebook_spec_labels_type_0 import NotebookSpecLabelsType0
        from ..models.quantum_resources import QuantumResources
        from ..models.resources import Resources
        from ..models.volume import Volume

        d = {k: v for k, v in src_dict.items() if v is not None}
        _env = d.pop("env", UNSET)
        env: NotebookEnv | Unset
        if isinstance(_env, Unset):
            env = UNSET
        else:
            env = NotebookEnv.from_dict(_env)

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

        def _parse_labels(data: object) -> None | NotebookSpecLabelsType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                labels_type_0 = NotebookSpecLabelsType0.from_dict(data)

                return labels_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | NotebookSpecLabelsType0 | Unset, data)

        labels = _parse_labels(d.pop("labels", UNSET))

        name = d.pop("name", UNSET)

        _quantum_resources = d.pop("quantumResources", UNSET)
        quantum_resources: QuantumResources | Unset
        if isinstance(_quantum_resources, Unset):
            quantum_resources = UNSET
        else:
            quantum_resources = QuantumResources.from_dict(_quantum_resources)

        _resources = d.pop("resources", UNSET)
        resources: Resources | Unset
        if isinstance(_resources, Unset):
            resources = UNSET
        else:
            resources = Resources.from_dict(_resources)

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

        def _parse_timeout_auto_restart(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        timeout_auto_restart = _parse_timeout_auto_restart(
            d.pop("timeoutAutoRestart", UNSET)
        )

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

        notebook_spec = cls(
            env=env,
            env_vars=env_vars,
            labels=labels,
            name=name,
            quantum_resources=quantum_resources,
            resources=resources,
            ssh_public_keys=ssh_public_keys,
            timeout_auto_restart=timeout_auto_restart,
            unsecure_http=unsecure_http,
            volumes=volumes,
        )

        notebook_spec.additional_properties = d
        return notebook_spec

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
