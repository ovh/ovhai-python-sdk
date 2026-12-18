from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..ovhai_types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.git_credentials import GitCredentials
    from ..models.s3_credentials import S3Credentials


T = TypeVar("T", bound="Credentials")


@_attrs_define
class Credentials:
    """
    Attributes:
        git (GitCredentials | Unset):
        s3 (S3Credentials | Unset):
    """

    git: GitCredentials | Unset = UNSET
    s3: S3Credentials | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        git: dict[str, Any] | Unset = UNSET
        if not isinstance(self.git, Unset):
            git = self.git.to_dict()

        s3: dict[str, Any] | Unset = UNSET
        if not isinstance(self.s3, Unset):
            s3 = self.s3.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if git is not UNSET:
            field_dict["git"] = git
        if s3 is not UNSET:
            field_dict["s3"] = s3

        return field_dict

    @classmethod
    def from_dict(cls: type[T], src_dict: Mapping[str, Any]) -> T:
        from ..models.git_credentials import GitCredentials
        from ..models.s3_credentials import S3Credentials

        d = {k: v for k, v in src_dict.items() if v is not None}
        _git = d.pop("git", UNSET)
        git: GitCredentials | Unset
        if isinstance(_git, Unset):
            git = UNSET
        else:
            git = GitCredentials.from_dict(_git)

        _s3 = d.pop("s3", UNSET)
        s3: S3Credentials | Unset
        if isinstance(_s3, Unset):
            s3 = UNSET
        else:
            s3 = S3Credentials.from_dict(_s3)

        credentials = cls(
            git=git,
            s3=s3,
        )

        credentials.additional_properties = d
        return credentials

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
