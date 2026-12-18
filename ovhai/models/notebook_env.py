from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="NotebookEnv")


@_attrs_define
class NotebookEnv:
    """
    Attributes:
        editor_id (str | Unset): Desired editor. Full list by running 'ovhai capabilities editor list' Example:
            jupyterlab.
        framework_id (str | Unset): Desired framework. Full list by running 'ovhai capabilities framework list' Example:
            conda.
        framework_version (str | Unset): Desired version. Full list by running 'ovhai capabilities framework get
            <framework_id>' Example: conda-py39-cudaDevel11.8-v22-4.
    """

    editor_id: str | Unset = UNSET
    framework_id: str | Unset = UNSET
    framework_version: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        editor_id = self.editor_id

        framework_id = self.framework_id

        framework_version = self.framework_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if editor_id is not UNSET:
            field_dict["editorId"] = editor_id
        if framework_id is not UNSET:
            field_dict["frameworkId"] = framework_id
        if framework_version is not UNSET:
            field_dict["frameworkVersion"] = framework_version

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}
        editor_id = d.pop("editorId", UNSET)

        framework_id = d.pop("frameworkId", UNSET)

        framework_version = d.pop("frameworkVersion", UNSET)

        notebook_env = cls(
            editor_id=editor_id,
            framework_id=framework_id,
            framework_version=framework_version,
        )

        notebook_env.additional_properties = d
        return notebook_env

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
