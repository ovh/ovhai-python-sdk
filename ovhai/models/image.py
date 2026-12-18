from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.framework import Framework
    from ..models.partner import Partner


T = TypeVar("T", bound="Image")


@_attrs_define
class Image:
    """
    Attributes:
        created_at (str | Unset):
        description (None | str | Unset):
        doc_url (None | str | Unset):
        editor_id (None | str | Unset):
        framework (Framework | Unset):
        framework_id (None | str | Unset):
        id (str | Unset):
        licensing (str | Unset):
        logo_url (None | str | Unset):
        name (str | Unset):
        partner (Partner | Unset):
        partner_id (None | str | Unset):
        product (str | Unset):
        source (str | Unset):
    """

    created_at: str | Unset = UNSET
    description: None | str | Unset = UNSET
    doc_url: None | str | Unset = UNSET
    editor_id: None | str | Unset = UNSET
    framework: Framework | Unset = UNSET
    framework_id: None | str | Unset = UNSET
    id: str | Unset = UNSET
    licensing: str | Unset = UNSET
    logo_url: None | str | Unset = UNSET
    name: str | Unset = UNSET
    partner: Partner | Unset = UNSET
    partner_id: None | str | Unset = UNSET
    product: str | Unset = UNSET
    source: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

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

        editor_id: None | str | Unset
        if isinstance(self.editor_id, Unset):
            editor_id = UNSET
        else:
            editor_id = self.editor_id

        framework: dict[str, Any] | Unset = UNSET
        if not isinstance(self.framework, Unset):
            framework = self.framework.to_dict()

        framework_id: None | str | Unset
        if isinstance(self.framework_id, Unset):
            framework_id = UNSET
        else:
            framework_id = self.framework_id

        id = self.id

        licensing = self.licensing

        logo_url: None | str | Unset
        if isinstance(self.logo_url, Unset):
            logo_url = UNSET
        else:
            logo_url = self.logo_url

        name = self.name

        partner: dict[str, Any] | Unset = UNSET
        if not isinstance(self.partner, Unset):
            partner = self.partner.to_dict()

        partner_id: None | str | Unset
        if isinstance(self.partner_id, Unset):
            partner_id = UNSET
        else:
            partner_id = self.partner_id

        product = self.product

        source = self.source

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if description is not UNSET:
            field_dict["description"] = description
        if doc_url is not UNSET:
            field_dict["docUrl"] = doc_url
        if editor_id is not UNSET:
            field_dict["editorId"] = editor_id
        if framework is not UNSET:
            field_dict["framework"] = framework
        if framework_id is not UNSET:
            field_dict["frameworkId"] = framework_id
        if id is not UNSET:
            field_dict["id"] = id
        if licensing is not UNSET:
            field_dict["licensing"] = licensing
        if logo_url is not UNSET:
            field_dict["logoUrl"] = logo_url
        if name is not UNSET:
            field_dict["name"] = name
        if partner is not UNSET:
            field_dict["partner"] = partner
        if partner_id is not UNSET:
            field_dict["partnerId"] = partner_id
        if product is not UNSET:
            field_dict["product"] = product
        if source is not UNSET:
            field_dict["source"] = source

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.framework import Framework
        from ..models.partner import Partner

        d = {k: v for k, v in src_dict.items() if v is not None}
        created_at = d.pop("createdAt", UNSET)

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

        def _parse_editor_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        editor_id = _parse_editor_id(d.pop("editorId", UNSET))

        _framework = d.pop("framework", UNSET)
        framework: Framework | Unset
        if isinstance(_framework, Unset):
            framework = UNSET
        else:
            framework = Framework.from_dict(_framework)

        def _parse_framework_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        framework_id = _parse_framework_id(d.pop("frameworkId", UNSET))

        id = d.pop("id", UNSET)

        licensing = d.pop("licensing", UNSET)

        def _parse_logo_url(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        logo_url = _parse_logo_url(d.pop("logoUrl", UNSET))

        name = d.pop("name", UNSET)

        _partner = d.pop("partner", UNSET)
        partner: Partner | Unset
        if isinstance(_partner, Unset):
            partner = UNSET
        else:
            partner = Partner.from_dict(_partner)

        def _parse_partner_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_id = _parse_partner_id(d.pop("partnerId", UNSET))

        product = d.pop("product", UNSET)

        source = d.pop("source", UNSET)

        image = cls(
            created_at=created_at,
            description=description,
            doc_url=doc_url,
            editor_id=editor_id,
            framework=framework,
            framework_id=framework_id,
            id=id,
            licensing=licensing,
            logo_url=logo_url,
            name=name,
            partner=partner,
            partner_id=partner_id,
            product=product,
            source=source,
        )

        image.additional_properties = d
        return image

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
