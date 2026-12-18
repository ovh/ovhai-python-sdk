from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="CapabilityNotebookFramework")


@_attrs_define
class CapabilityNotebookFramework:
    """
    Attributes:
        description (str | Unset): Short description of the framework Example: An end-to-end open source machine
            learning platform.
        doc_url (str | Unset): URL toward frameworks documentation Example: https://www.tensorflow.org/api_docs.
        id (str | Unset): unique framework id Example: tensorflow.
        logo_url (str | Unset): url toward the logo to illustrate the framework Example:
            https://storage.gra.cloud.ovh.net/v1/AUTH_00000000000000000000000000000000/logo/tensorflow.svg.
        name (str | Unset): Name of the base framework Example: Tensorflow.
        saved_paths (list[str] | Unset): paths that are saved between start & stop of notebooks Example: ['/workspace'].
        type_ (str | Unset): Type of the framework' Example: Quantum.
        versions (list[str] | Unset): Specific version for the framework Example: ['2.4.1-ovh.beta.0'].
    """

    description: str | Unset = UNSET
    doc_url: str | Unset = UNSET
    id: str | Unset = UNSET
    logo_url: str | Unset = UNSET
    name: str | Unset = UNSET
    saved_paths: list[str] | Unset = UNSET
    type_: str | Unset = UNSET
    versions: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description = self.description

        doc_url = self.doc_url

        id = self.id

        logo_url = self.logo_url

        name = self.name

        saved_paths: list[str] | Unset = UNSET
        if not isinstance(self.saved_paths, Unset):
            saved_paths = self.saved_paths

        type_ = self.type_

        versions: list[str] | Unset = UNSET
        if not isinstance(self.versions, Unset):
            versions = self.versions

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if doc_url is not UNSET:
            field_dict["docUrl"] = doc_url
        if id is not UNSET:
            field_dict["id"] = id
        if logo_url is not UNSET:
            field_dict["logoUrl"] = logo_url
        if name is not UNSET:
            field_dict["name"] = name
        if saved_paths is not UNSET:
            field_dict["savedPaths"] = saved_paths
        if type_ is not UNSET:
            field_dict["type"] = type_
        if versions is not UNSET:
            field_dict["versions"] = versions

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}
        description = d.pop("description", UNSET)

        doc_url = d.pop("docUrl", UNSET)

        id = d.pop("id", UNSET)

        logo_url = d.pop("logoUrl", UNSET)

        name = d.pop("name", UNSET)

        saved_paths = cast(list[str], d.pop("savedPaths", UNSET))

        type_ = d.pop("type", UNSET)

        versions = cast(list[str], d.pop("versions", UNSET))

        capability_notebook_framework = cls(
            description=description,
            doc_url=doc_url,
            id=id,
            logo_url=logo_url,
            name=name,
            saved_paths=saved_paths,
            type_=type_,
            versions=versions,
        )

        capability_notebook_framework.additional_properties = d
        return capability_notebook_framework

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
