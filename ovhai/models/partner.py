from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract import Contract


T = TypeVar("T", bound="Partner")


@_attrs_define
class Partner:
    """
    Attributes:
        contract (Contract | Unset):
        created_at (str | Unset):
        description (str | Unset):
        id (str | Unset):
        name (str | Unset):
        project_uuid (str | Unset):
        updated_at (str | Unset):
        uuid (str | Unset):
    """

    contract: Contract | Unset = UNSET
    created_at: str | Unset = UNSET
    description: str | Unset = UNSET
    id: str | Unset = UNSET
    name: str | Unset = UNSET
    project_uuid: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract: dict[str, Any] | Unset = UNSET
        if not isinstance(self.contract, Unset):
            contract = self.contract.to_dict()

        created_at = self.created_at

        description = self.description

        id = self.id

        name = self.name

        project_uuid = self.project_uuid

        updated_at = self.updated_at

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if contract is not UNSET:
            field_dict["contract"] = contract
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if description is not UNSET:
            field_dict["description"] = description
        if id is not UNSET:
            field_dict["id"] = id
        if name is not UNSET:
            field_dict["name"] = name
        if project_uuid is not UNSET:
            field_dict["projectUuid"] = project_uuid
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract import Contract

        d = {k: v for k, v in src_dict.items() if v is not None}
        _contract = d.pop("contract", UNSET)
        contract: Contract | Unset
        if isinstance(_contract, Unset):
            contract = UNSET
        else:
            contract = Contract.from_dict(_contract)

        created_at = d.pop("createdAt", UNSET)

        description = d.pop("description", UNSET)

        id = d.pop("id", UNSET)

        name = d.pop("name", UNSET)

        project_uuid = d.pop("projectUuid", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        uuid = d.pop("uuid", UNSET)

        partner = cls(
            contract=contract,
            created_at=created_at,
            description=description,
            id=id,
            name=name,
            project_uuid=project_uuid,
            updated_at=updated_at,
            uuid=uuid,
        )

        partner.additional_properties = d
        return partner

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
