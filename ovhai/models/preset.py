from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.preset_type import PresetType
from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.doc_url import DocURL
    from ..models.preset_capabilities import PresetCapabilities
    from ..models.preset_partner import PresetPartner


T = TypeVar("T", bound="Preset")


@_attrs_define
class Preset:
    """
    Attributes:
        capabilities (PresetCapabilities | Unset):
        descriptions (list[str] | Unset):
        doc_url (list[DocURL] | Unset):
        id (str | Unset):
        logo_url (str | Unset):
        name (str | Unset):
        partner (PresetPartner | Unset):
        snippet (str | Unset):
        type_ (PresetType | Unset):
    """

    capabilities: PresetCapabilities | Unset = UNSET
    descriptions: list[str] | Unset = UNSET
    doc_url: list[DocURL] | Unset = UNSET
    id: str | Unset = UNSET
    logo_url: str | Unset = UNSET
    name: str | Unset = UNSET
    partner: PresetPartner | Unset = UNSET
    snippet: str | Unset = UNSET
    type_: PresetType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        capabilities: dict[str, Any] | Unset = UNSET
        if not isinstance(self.capabilities, Unset):
            capabilities = self.capabilities.to_dict()

        descriptions: list[str] | Unset = UNSET
        if not isinstance(self.descriptions, Unset):
            descriptions = self.descriptions

        doc_url: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.doc_url, Unset):
            doc_url = []
            for doc_url_item_data in self.doc_url:
                doc_url_item = doc_url_item_data.to_dict()
                doc_url.append(doc_url_item)

        id = self.id

        logo_url = self.logo_url

        name = self.name

        partner: dict[str, Any] | Unset = UNSET
        if not isinstance(self.partner, Unset):
            partner = self.partner.to_dict()

        snippet = self.snippet

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_.value

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if capabilities is not UNSET:
            field_dict["capabilities"] = capabilities
        if descriptions is not UNSET:
            field_dict["descriptions"] = descriptions
        if doc_url is not UNSET:
            field_dict["docUrl"] = doc_url
        if id is not UNSET:
            field_dict["id"] = id
        if logo_url is not UNSET:
            field_dict["logoUrl"] = logo_url
        if name is not UNSET:
            field_dict["name"] = name
        if partner is not UNSET:
            field_dict["partner"] = partner
        if snippet is not UNSET:
            field_dict["snippet"] = snippet
        if type_ is not UNSET:
            field_dict["type"] = type_

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.doc_url import DocURL
        from ..models.preset_capabilities import PresetCapabilities
        from ..models.preset_partner import PresetPartner

        d = {k: v for k, v in src_dict.items() if v is not None}
        _capabilities = d.pop("capabilities", UNSET)
        capabilities: PresetCapabilities | Unset
        if isinstance(_capabilities, Unset):
            capabilities = UNSET
        else:
            capabilities = PresetCapabilities.from_dict(_capabilities)

        descriptions = cast(list[str], d.pop("descriptions", UNSET))

        _doc_url = d.pop("docUrl", UNSET)
        doc_url: list[DocURL] | Unset = UNSET
        if _doc_url is not UNSET:
            doc_url = []
            for doc_url_item_data in _doc_url:
                doc_url_item = DocURL.from_dict(doc_url_item_data)

                doc_url.append(doc_url_item)

        id = d.pop("id", UNSET)

        logo_url = d.pop("logoUrl", UNSET)

        name = d.pop("name", UNSET)

        _partner = d.pop("partner", UNSET)
        partner: PresetPartner | Unset
        if isinstance(_partner, Unset):
            partner = UNSET
        else:
            partner = PresetPartner.from_dict(_partner)

        snippet = d.pop("snippet", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: PresetType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = PresetType(_type_)

        preset = cls(
            capabilities=capabilities,
            descriptions=descriptions,
            doc_url=doc_url,
            id=id,
            logo_url=logo_url,
            name=name,
            partner=partner,
            snippet=snippet,
            type_=type_,
        )

        preset.additional_properties = d
        return preset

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
