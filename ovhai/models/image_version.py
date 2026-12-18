from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.image import Image
    from ..models.image_mirror_status import ImageMirrorStatus


T = TypeVar("T", bound="ImageVersion")


@_attrs_define
class ImageVersion:
    """
    Attributes:
        created_at (str | Unset):
        default (bool | Unset):
        editor_version (None | str | Unset):
        framework_version (None | str | Unset):
        image (Image | Unset):
        image_id (None | str | Unset):
        mirror_status (ImageMirrorStatus | Unset):
        partner_id (None | str | Unset):
        published (bool | Unset):
        published_at (None | str | Unset):
        size (int | None | Unset):
        tag (str | Unset):
        updated_at (str | Unset):
        uuid (str | Unset):
    """

    created_at: str | Unset = UNSET
    default: bool | Unset = UNSET
    editor_version: None | str | Unset = UNSET
    framework_version: None | str | Unset = UNSET
    image: Image | Unset = UNSET
    image_id: None | str | Unset = UNSET
    mirror_status: ImageMirrorStatus | Unset = UNSET
    partner_id: None | str | Unset = UNSET
    published: bool | Unset = UNSET
    published_at: None | str | Unset = UNSET
    size: int | None | Unset = UNSET
    tag: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    uuid: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        created_at = self.created_at

        default = self.default

        editor_version: None | str | Unset
        if isinstance(self.editor_version, Unset):
            editor_version = UNSET
        else:
            editor_version = self.editor_version

        framework_version: None | str | Unset
        if isinstance(self.framework_version, Unset):
            framework_version = UNSET
        else:
            framework_version = self.framework_version

        image: dict[str, Any] | Unset = UNSET
        if not isinstance(self.image, Unset):
            image = self.image.to_dict()

        image_id: None | str | Unset
        if isinstance(self.image_id, Unset):
            image_id = UNSET
        else:
            image_id = self.image_id

        mirror_status: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mirror_status, Unset):
            mirror_status = self.mirror_status.to_dict()

        partner_id: None | str | Unset
        if isinstance(self.partner_id, Unset):
            partner_id = UNSET
        else:
            partner_id = self.partner_id

        published = self.published

        published_at: None | str | Unset
        if isinstance(self.published_at, Unset):
            published_at = UNSET
        else:
            published_at = self.published_at

        size: int | None | Unset
        if isinstance(self.size, Unset):
            size = UNSET
        else:
            size = self.size

        tag = self.tag

        updated_at = self.updated_at

        uuid = self.uuid

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if default is not UNSET:
            field_dict["default"] = default
        if editor_version is not UNSET:
            field_dict["editorVersion"] = editor_version
        if framework_version is not UNSET:
            field_dict["frameworkVersion"] = framework_version
        if image is not UNSET:
            field_dict["image"] = image
        if image_id is not UNSET:
            field_dict["imageId"] = image_id
        if mirror_status is not UNSET:
            field_dict["mirrorStatus"] = mirror_status
        if partner_id is not UNSET:
            field_dict["partnerId"] = partner_id
        if published is not UNSET:
            field_dict["published"] = published
        if published_at is not UNSET:
            field_dict["publishedAt"] = published_at
        if size is not UNSET:
            field_dict["size"] = size
        if tag is not UNSET:
            field_dict["tag"] = tag
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if uuid is not UNSET:
            field_dict["uuid"] = uuid

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.image import Image
        from ..models.image_mirror_status import ImageMirrorStatus

        d = {k: v for k, v in src_dict.items() if v is not None}
        created_at = d.pop("createdAt", UNSET)

        default = d.pop("default", UNSET)

        def _parse_editor_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        editor_version = _parse_editor_version(d.pop("editorVersion", UNSET))

        def _parse_framework_version(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        framework_version = _parse_framework_version(d.pop("frameworkVersion", UNSET))

        _image = d.pop("image", UNSET)
        image: Image | Unset
        if isinstance(_image, Unset):
            image = UNSET
        else:
            image = Image.from_dict(_image)

        def _parse_image_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        image_id = _parse_image_id(d.pop("imageId", UNSET))

        _mirror_status = d.pop("mirrorStatus", UNSET)
        mirror_status: ImageMirrorStatus | Unset
        if isinstance(_mirror_status, Unset):
            mirror_status = UNSET
        else:
            mirror_status = ImageMirrorStatus.from_dict(_mirror_status)

        def _parse_partner_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        partner_id = _parse_partner_id(d.pop("partnerId", UNSET))

        published = d.pop("published", UNSET)

        def _parse_published_at(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        published_at = _parse_published_at(d.pop("publishedAt", UNSET))

        def _parse_size(data: object) -> int | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(int | None | Unset, data)

        size = _parse_size(d.pop("size", UNSET))

        tag = d.pop("tag", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        uuid = d.pop("uuid", UNSET)

        image_version = cls(
            created_at=created_at,
            default=default,
            editor_version=editor_version,
            framework_version=framework_version,
            image=image,
            image_id=image_id,
            mirror_status=mirror_status,
            partner_id=partner_id,
            published=published,
            published_at=published_at,
            size=size,
            tag=tag,
            updated_at=updated_at,
            uuid=uuid,
        )

        image_version.additional_properties = d
        return image_version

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
