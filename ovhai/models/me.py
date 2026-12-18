from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.me_role import MeRole
from ..models.me_token_kind import MeTokenKind
from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.project_quotas import ProjectQuotas


T = TypeVar("T", bound="Me")


@_attrs_define
class Me:
    """
    Attributes:
        name (str | Unset): Openstack user name Example: user.
        quotas (ProjectQuotas | Unset):
        role (MeRole | Unset):
        tenant (str | Unset): Openstack tenant Example: 226611a69e109427083f154c9cc858f58.
        token_kind (MeTokenKind | Unset): Token kind for current user
        trust_id (str | Unset): Trust used to access the object storage Example: 226611a69e109427083f154c9cc858f58.
    """

    name: str | Unset = UNSET
    quotas: ProjectQuotas | Unset = UNSET
    role: MeRole | Unset = UNSET
    tenant: str | Unset = UNSET
    token_kind: MeTokenKind | Unset = UNSET
    trust_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        quotas: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quotas, Unset):
            quotas = self.quotas.to_dict()

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role.value

        tenant = self.tenant

        token_kind: str | Unset = UNSET
        if not isinstance(self.token_kind, Unset):
            token_kind = self.token_kind.value

        trust_id = self.trust_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if quotas is not UNSET:
            field_dict["quotas"] = quotas
        if role is not UNSET:
            field_dict["role"] = role
        if tenant is not UNSET:
            field_dict["tenant"] = tenant
        if token_kind is not UNSET:
            field_dict["tokenKind"] = token_kind
        if trust_id is not UNSET:
            field_dict["trustId"] = trust_id

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.project_quotas import ProjectQuotas

        d = {k: v for k, v in src_dict.items() if v is not None}
        name = d.pop("name", UNSET)

        _quotas = d.pop("quotas", UNSET)
        quotas: ProjectQuotas | Unset
        if isinstance(_quotas, Unset):
            quotas = UNSET
        else:
            quotas = ProjectQuotas.from_dict(_quotas)

        _role = d.pop("role", UNSET)
        role: MeRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = MeRole(_role)

        tenant = d.pop("tenant", UNSET)

        _token_kind = d.pop("tokenKind", UNSET)
        token_kind: MeTokenKind | Unset
        if isinstance(_token_kind, Unset):
            token_kind = UNSET
        else:
            token_kind = MeTokenKind(_token_kind)

        trust_id = d.pop("trustId", UNSET)

        me = cls(
            name=name,
            quotas=quotas,
            role=role,
            tenant=tenant,
            token_kind=token_kind,
            trust_id=trust_id,
        )

        me.additional_properties = d
        return me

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
