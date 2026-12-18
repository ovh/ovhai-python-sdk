from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="UpdateFramework")


@_attrs_define
class UpdateFramework:
    """
    Attributes:
        description (None | str | Unset): Framework description
        doc_url (None | str | Unset): Framework documentation URL
        logo_url (None | str | Unset): Framework logo URL
        name (None | str | Unset): Framework Name
        reset_saved_paths (bool | None | Unset): Reset saved paths
        saved_paths (list[str] | Unset): Saved paths
        supported_qpus (list[str] | Unset): Supported QPU flavors
        type_ (None | str | Unset): Framework Type
    """

    description: None | str | Unset = UNSET
    doc_url: None | str | Unset = UNSET
    logo_url: None | str | Unset = UNSET
    name: None | str | Unset = UNSET
    reset_saved_paths: bool | None | Unset = UNSET
    saved_paths: list[str] | Unset = UNSET
    supported_qpus: list[str] | Unset = UNSET
    type_: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        description: None | str | Unset
        if isinstance(self.description, Unset):
            description = UNSET
        else:
            description = self.description

        doc_url: None | str | Unset
        if isinstance(self.doc_url, Unset):
            doc_url = UNSET
        else:
            doc_url = self.doc_url

        logo_url: None | str | Unset
        if isinstance(self.logo_url, Unset):
            logo_url = UNSET
        else:
            logo_url = self.logo_url

        name: None | str | Unset
        if isinstance(self.name, Unset):
            name = UNSET
        else:
            name = self.name

        reset_saved_paths: bool | None | Unset
        if isinstance(self.reset_saved_paths, Unset):
            reset_saved_paths = UNSET
        else:
            reset_saved_paths = self.reset_saved_paths

        saved_paths: list[str] | Unset = UNSET
        if not isinstance(self.saved_paths, Unset):
            saved_paths = self.saved_paths

        supported_qpus: list[str] | Unset = UNSET
        if not isinstance(self.supported_qpus, Unset):
            supported_qpus = self.supported_qpus

        type_: None | str | Unset
        if isinstance(self.type_, Unset):
            type_ = UNSET
        else:
            type_ = self.type_

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if doc_url is not UNSET:
            field_dict["docUrl"] = doc_url
        if logo_url is not UNSET:
            field_dict["logoUrl"] = logo_url
        if name is not UNSET:
            field_dict["name"] = name
        if reset_saved_paths is not UNSET:
            field_dict["resetSavedPaths"] = reset_saved_paths
        if saved_paths is not UNSET:
            field_dict["savedPaths"] = saved_paths
        if supported_qpus is not UNSET:
            field_dict["supportedQpus"] = supported_qpus
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_description(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        description = _parse_description(d.pop("description", UNSET))

        def _parse_doc_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        doc_url = _parse_doc_url(d.pop("docUrl", UNSET))

        def _parse_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_url = _parse_logo_url(d.pop("logoUrl", UNSET))

        def _parse_name(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        name = _parse_name(d.pop("name", UNSET))

        def _parse_reset_saved_paths(data: object) -> bool | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(bool | None | Unset, data)

        reset_saved_paths = _parse_reset_saved_paths(d.pop("resetSavedPaths", UNSET))

        saved_paths = cast(list[str], d.pop("savedPaths", UNSET))

        supported_qpus = cast(list[str], d.pop("supportedQpus", UNSET))

        def _parse_type_(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        type_ = _parse_type_(d.pop("type", UNSET))

        update_framework = cls(
            description=description,
            doc_url=doc_url,
            logo_url=logo_url,
            name=name,
            reset_saved_paths=reset_saved_paths,
            saved_paths=saved_paths,
            supported_qpus=supported_qpus,
            type_=type_,
        )

        update_framework.additional_properties = d
        return update_framework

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
