from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.token_spec_role import TokenSpecRole
from ..ovhai_types import UNSET, Unset

T = TypeVar("T", bound="TokenSpec")


@_attrs_define
class TokenSpec:
    """
    Attributes:
        label_selector (None | str | Unset): Label selector used to filter resource for the token
        name (str | Unset): Token name Example: dev-team-access.
        role (TokenSpecRole | Unset): permissions granted to the token
    """

    label_selector: None | str | Unset = UNSET
    name: str | Unset = UNSET
    role: TokenSpecRole | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        label_selector: None | str | Unset
        if isinstance(self.label_selector, Unset):
            label_selector = UNSET
        else:
            label_selector = self.label_selector

        name = self.name

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if label_selector is not UNSET:
            field_dict["labelSelector"] = label_selector
        if name is not UNSET:
            field_dict["name"] = name
        if role is not UNSET:
            field_dict["role"] = role

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_label_selector(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        label_selector = _parse_label_selector(d.pop("labelSelector", UNSET))

        name = d.pop("name", UNSET)

        _role = d.pop("role", UNSET)
        role: TokenSpecRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = TokenSpecRole(_role)

        token_spec = cls(
            label_selector=label_selector,
            name=name,
            role=role,
        )

        token_spec.additional_properties = d
        return token_spec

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
