from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.data_store_owner import DataStoreOwner
from ..models.data_store_type import DataStoreType
from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.credentials import Credentials


T = TypeVar("T", bound="DataStore")


@_attrs_define
class DataStore:
    """
    Attributes:
        alias (str | Unset):
        credentials (Credentials | Unset):
        endpoint (None | str | Unset):
        owner (DataStoreOwner | Unset):
        type_ (DataStoreType | Unset):
    """

    alias: str | Unset = UNSET
    credentials: Credentials | Unset = UNSET
    endpoint: None | str | Unset = UNSET
    owner: DataStoreOwner | Unset = UNSET
    type_: DataStoreType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        alias = self.alias

        credentials: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credentials, Unset):
            credentials = self.credentials.to_dict()

        endpoint: None | str | Unset
        if isinstance(self.endpoint, Unset):
            endpoint = UNSET
        else:
            endpoint = self.endpoint

        owner: str | Unset = UNSET
        if not isinstance(self.owner, Unset):
            owner = self.owner.value

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if alias is not UNSET:
            field_dict["alias"] = alias
        if credentials is not UNSET:
            field_dict["credentials"] = credentials
        if endpoint is not UNSET:
            field_dict["endpoint"] = endpoint
        if owner is not UNSET:
            field_dict["owner"] = owner
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.credentials import Credentials

        d = {k: v for k, v in src_dict.items() if v is not None}
        alias = d.pop("alias", UNSET)

        _credentials = d.pop("credentials", UNSET)
        credentials: Credentials | Unset
        if isinstance(_credentials, Unset):
            credentials = UNSET
        else:
            credentials = Credentials.from_dict(_credentials)

        def _parse_endpoint(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        endpoint = _parse_endpoint(d.pop("endpoint", UNSET))

        _owner = d.pop("owner", UNSET)
        owner: DataStoreOwner | Unset
        if isinstance(_owner, Unset):
            owner = UNSET
        else:
            owner = DataStoreOwner(_owner)

        _type_ = d.pop("type", UNSET)
        type_: DataStoreType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = DataStoreType(_type_)

        data_store = cls(
            alias=alias,
            credentials=credentials,
            endpoint=endpoint,
            owner=owner,
            type_=type_,
        )

        data_store.additional_properties = d
        return data_store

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
