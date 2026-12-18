from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_terms_of_service import ContractTermsOfService


T = TypeVar("T", bound="Contract")


@_attrs_define
class Contract:
    """
    Attributes:
        created_at (str | Unset):
        id (str | Unset):
        signed_at (None | str | Unset):
        terms_of_service (ContractTermsOfService | Unset):
        updated_at (str | Unset):
    """

    created_at: str | Unset = UNSET
    id: str | Unset = UNSET
    signed_at: None | str | Unset = UNSET
    terms_of_service: ContractTermsOfService | Unset = UNSET
    updated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        id = self.id

        signed_at: None | str | Unset
        if isinstance(self.signed_at, Unset):
            signed_at = UNSET
        else:
            signed_at = self.signed_at

        terms_of_service: dict[str, Any] | Unset = UNSET
        if not isinstance(self.terms_of_service, Unset):
            terms_of_service = self.terms_of_service.to_dict()

        updated_at = self.updated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if id is not UNSET:
            field_dict["id"] = id
        if signed_at is not UNSET:
            field_dict["signedAt"] = signed_at
        if terms_of_service is not UNSET:
            field_dict["termsOfService"] = terms_of_service
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.contract_terms_of_service import ContractTermsOfService

        d = {k: v for k, v in src_dict.items() if v is not None}
        created_at = d.pop("createdAt", UNSET)

        id = d.pop("id", UNSET)

        def _parse_signed_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        signed_at = _parse_signed_at(d.pop("signedAt", UNSET))

        _terms_of_service = d.pop("termsOfService", UNSET)
        terms_of_service: ContractTermsOfService | Unset
        if isinstance(_terms_of_service, Unset):
            terms_of_service = UNSET
        else:
            terms_of_service = ContractTermsOfService.from_dict(_terms_of_service)

        updated_at = d.pop("updatedAt", UNSET)

        contract = cls(
            created_at=created_at,
            id=id,
            signed_at=signed_at,
            terms_of_service=terms_of_service,
            updated_at=updated_at,
        )

        contract.additional_properties = d
        return contract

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
