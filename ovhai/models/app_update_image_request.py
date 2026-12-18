from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.app_update_image_spec import AppUpdateImageSpec


T = TypeVar("T", bound="AppUpdateImageRequest")


@_attrs_define
class AppUpdateImageRequest:
    """
    Attributes:
        id (None | str | Unset): id of the app
        spec (AppUpdateImageSpec | Unset):
    """

    id: None | str | Unset = UNSET
    spec: AppUpdateImageSpec | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: None | str | Unset
        if isinstance(self.id, Unset):
            id = UNSET
        else:
            id = self.id

        spec: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spec, Unset):
            spec = self.spec.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if id is not UNSET:
            field_dict["id"] = id
        if spec is not UNSET:
            field_dict["spec"] = spec

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.app_update_image_spec import AppUpdateImageSpec

        d = {k: v for k, v in src_dict.items() if v is not None}

        def _parse_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        id = _parse_id(d.pop("id", UNSET))

        _spec = d.pop("spec", UNSET)
        spec: AppUpdateImageSpec | Unset
        if isinstance(_spec, Unset):
            spec = UNSET
        else:
            spec = AppUpdateImageSpec.from_dict(_spec)

        app_update_image_request = cls(
            id=id,
            spec=spec,
        )

        app_update_image_request.additional_properties = d
        return app_update_image_request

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
