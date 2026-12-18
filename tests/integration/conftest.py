"""Integration tests against the real OVHcloud AI API.

Configuration (environment variables, or a git-ignored `.env` at the repo root):
  OVHAI_TOKEN       AI token (required)
  OVHAI_BASE_URL    default https://gra.training.ai.cloud.ovh.net
Run:  pytest -m integration tests/integration
Most tests are read-only. The ones marked `write` create billable resources (notebooks, jobs, apps,
volumes...) and only run with OVHAI_ALLOW_WRITE=1: use a dedicated project, never a production one.
For BHS, set OVHAI_BASE_URL=https://bhs.training.ai.cloud.ovh.net and OVHAI_TEST_DATASTORE_ALIAS=BHS.
"""
import os
from pathlib import Path

import pytest

from ovhai import AuthenticatedClient
from ovhai.ovhai_types import Unset


def _load_dotenv() -> None:
    env = Path(__file__).resolve().parents[2] / ".env"
    if not env.exists():
        return
    for line in env.read_text().splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, v = line.split("=", 1)
            os.environ.setdefault(k.strip(), v.strip().strip("'\""))


_load_dotenv()


def pytest_collection_modifyitems(items):
    for item in items:
        if "integration" in str(item.fspath):
            item.add_marker(pytest.mark.integration)


@pytest.fixture(scope="session")
def client():
    token = os.environ.get("OVHAI_TOKEN")
    if not token:
        pytest.skip("OVHAI_TOKEN not set")
    base = os.environ.get("OVHAI_BASE_URL", "https://gra.training.ai.cloud.ovh.net")
    with AuthenticatedClient(base_url=base, token=token, raise_on_unexpected_status=False) as c:
        yield c


def pytest_configure(config):
    config.addinivalue_line("markers", "write: creates billable resources (needs OVHAI_ALLOW_WRITE=1)")


@pytest.fixture(autouse=True)
def _write_guard(request):
    if request.node.get_closest_marker("write") and os.environ.get("OVHAI_ALLOW_WRITE") != "1":
        pytest.skip("creates billable resources: set OVHAI_ALLOW_WRITE=1")


@pytest.fixture(scope="session")
def container(client):
    """An Object Storage container (data store alias GRA, Swift) usable as a volume / push-data target.

    Created through the SDK's own `data/auth/{alias}` route (Swift token + URL), emptied and deleted
    at the end. Set OVHAI_TEST_CONTAINER to use an existing one instead (never deleted).
    """
    import uuid

    import httpx

    from ovhai.api.data import get_v1_data_auth_alias

    alias = os.environ.get("OVHAI_TEST_DATASTORE_ALIAS", "GRA")
    existing = os.environ.get("OVHAI_TEST_CONTAINER")
    if existing:
        yield alias, existing
        return
    auth = get_v1_data_auth_alias.sync(alias=alias, client=client)
    props = getattr(auth, "additional_properties", None) or {}
    if "token" not in props or "url" not in props:
        pytest.skip(f"data store {alias} does not expose a Swift token/url")
    headers, base = {"X-Auth-Token": props["token"]}, props["url"].rstrip("/")
    name = f"ovhai-sdk-it-{uuid.uuid4().hex[:8]}"
    r = httpx.put(f"{base}/{name}", headers=headers, timeout=30)
    assert r.status_code in (201, 202, 204), (r.status_code, r.text[:200])
    try:
        yield alias, name
    finally:
        # a notebook/job mounting this container makes the platform create a user volume: remove it too
        from ovhai.api.volume import delete_v1_volume_id, get_v1_volume
        from ovhai.pagination import iter_items

        for vol in iter_items(get_v1_volume.sync_detailed, client=client):
            sources = [vol.data_store]
            if not isinstance(vol.volume_source, Unset):
                sources.append(vol.volume_source.data_store)
            if any(s is not None and not isinstance(s, Unset) and s.container == name for s in sources):
                delete_v1_volume_id.sync_detailed(id=vol.id, client=client)
        listing = httpx.get(f"{base}/{name}?format=json", headers=headers, timeout=30)
        for obj in listing.json() if listing.status_code == 200 else []:
            httpx.delete(f"{base}/{name}/{obj['name']}", headers=headers, timeout=30)
        httpx.delete(f"{base}/{name}", headers=headers, timeout=30)
