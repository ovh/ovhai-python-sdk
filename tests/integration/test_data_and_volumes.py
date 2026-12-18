"""Data stores (`ovhai datastore`) and user volumes (`ovhai volume`)."""
import pytest

from ovhai.api.data import get_v1_data, get_v1_data_alias, get_v1_data_auth_alias
from ovhai.api.volume import delete_v1_volume_id, get_v1_volume_id, post_v1_volume
from ovhai.api.volume import get_v1_volume
from ovhai.models import DataStoreVolumeSource, StandaloneVolumeSource, UserVolumeCreate, VolumeSource
from ovhai.pagination import iter_items

from .helpers import ok, unique, wait_gone


def test_datastores_readable(client):
    stores = get_v1_data.sync(client=client)
    assert stores
    for s in stores:
        got = get_v1_data_alias.sync(alias=s.alias, client=client)
        assert got is not None and got.alias == s.alias


def test_data_auth_returns_connection_info(client, container):
    alias, _ = container
    auth = get_v1_data_auth_alias.sync(alias=alias, client=client)
    assert auth is not None and auth.additional_properties  # token/url, never logged


@pytest.mark.write
def test_standalone_volume_lifecycle(client):
    name = unique("vol")
    v = ok(post_v1_volume.sync_detailed(client=client, body=UserVolumeCreate(
        volume_source=VolumeSource(standalone=StandaloneVolumeSource(name=name))))).parsed
    try:
        assert get_v1_volume_id.sync(id=v.id, client=client).id == v.id
        assert v.id in {x.id for x in iter_items(get_v1_volume.sync_detailed, client=client)}
    finally:
        delete_v1_volume_id.sync_detailed(id=v.id, client=client)
    wait_gone(lambda: get_v1_volume_id.sync_detailed(id=v.id, client=client), timeout=120, every=5)


@pytest.mark.write
def test_datastore_volume_lifecycle(client, container):
    alias, name = container
    v = ok(post_v1_volume.sync_detailed(client=client, body=UserVolumeCreate(
        volume_source=VolumeSource(data_store=DataStoreVolumeSource(alias=alias, container=name, prefix="sdk-it/")),
        cache=False))).parsed
    try:
        got = get_v1_volume_id.sync(id=v.id, client=client)
        ds = got.volume_source.data_store if got.volume_source.data_store else got.data_store
        assert ds.container == name
    finally:
        delete_v1_volume_id.sync_detailed(id=v.id, client=client)
    wait_gone(lambda: get_v1_volume_id.sync_detailed(id=v.id, client=client), timeout=120, every=5)
