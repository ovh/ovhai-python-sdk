"""Token & registry management. Needs an `administrator` token: OVHAI_ADMIN_TOKEN
(the operator/read tokens get 401 on these routes, also with the official CLI)."""
import os

import pytest

from ovhai import AuthenticatedClient
from ovhai.api.registry import registry_delete, registry_get, registry_get_all, registry_new, registry_update
from ovhai.api.token import token_delete, token_get, token_get_all, token_new, token_renew
from ovhai.models import Registry, RegistryUpdate, TokenSpec, TokenSpecRole
from ovhai.pagination import iter_items

from .helpers import ok, unique

pytestmark = pytest.mark.write


@pytest.fixture(scope="module")
def admin():
    token = os.environ.get("OVHAI_ADMIN_TOKEN")
    if not token:
        pytest.skip("OVHAI_ADMIN_TOKEN not set")
    base = os.environ.get("OVHAI_BASE_URL", "https://gra.training.ai.cloud.ovh.net")
    with AuthenticatedClient(base_url=base, token=token, raise_on_unexpected_status=False) as c:
        yield c


def test_token_lifecycle(admin):
    name = unique("tok")
    created = ok(token_new.sync_detailed(client=admin, body=TokenSpec(
        name=name, role=TokenSpecRole.AI_TRAINING_READ, label_selector="suite=sdk-it"))).parsed
    tid = created.id
    try:
        assert created.status.value  # the secret is only returned at creation
        assert tid in {t.id for t in iter_items(token_get_all.sync_detailed, client=admin)}
        assert token_get.sync(id=tid, client=admin).spec.name == name
        ok(token_renew.sync_detailed(id=tid, client=admin))
    finally:
        token_delete.sync_detailed(id=tid, client=admin)
    assert token_get.sync_detailed(id=tid, client=admin).status_code == 404


def test_registry_rejects_unreachable_registry(admin):
    """The API validates credentials against the registry: a bad one is a documented 400."""
    r = registry_new.sync_detailed(client=admin, body=Registry(
        url="https://registry.example.com", username="sdk-it", password="not-a-real-password"))
    assert r.status_code == 400
    assert "registry" in r.parsed.message


def test_registry_lifecycle(admin):
    """Needs a real registry: OVHAI_TEST_REGISTRY_URL / _USERNAME / _PASSWORD (e.g. a Docker Hub read token)."""
    env = [os.environ.get(f"OVHAI_TEST_REGISTRY_{k}") for k in ("URL", "USERNAME", "PASSWORD")]
    if not all(env):
        pytest.skip("OVHAI_TEST_REGISTRY_URL/USERNAME/PASSWORD not set")
    url, username, password = env
    created = ok(registry_new.sync_detailed(client=admin, body=Registry(url=url, username=username, password=password))).parsed
    rid = created.id
    try:
        assert rid in {r.id for r in iter_items(registry_get_all.sync_detailed, client=admin)}
        assert registry_get.sync(id=rid, client=admin).username == username
        ok(registry_update.sync_detailed(id=rid, client=admin, body=RegistryUpdate(password=password)))
    finally:
        registry_delete.sync_detailed(id=rid, client=admin)
    assert registry_get.sync_detailed(id=rid, client=admin).status_code == 404
