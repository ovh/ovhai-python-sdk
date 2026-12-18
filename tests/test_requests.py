"""Offline tests of the request layer (httpx mocked)."""
import pytest

from ovhai import AuthenticatedClient
from ovhai.ovhai_types import UNSET
from ovhai.api.job import job_get_all
from ovhai.api.me import me
from ovhai.models import Order

BASE = "https://gra.training.ai.cloud.ovh.net"


@pytest.fixture
def client():
    return AuthenticatedClient(base_url=BASE, token="t")


def test_me(httpx_mock, client):
    httpx_mock.add_response(url=f"{BASE}/v1/me", json={"id": "abc", "role": "administrator"}, status_code=200)
    r = me.sync_detailed(client=client)
    assert r.status_code == 200 and r.parsed is not None
    assert httpx_mock.get_request().headers["Authorization"] == "Bearer t"


def test_job_list_with_null_volumes(httpx_mock, client):
    job = {"id": "00000000-0000-0000-0000-000000000000", "status": {"dataSync": [{"status": {"progress": [{"notebookVolume": None, "appVolume": None}]}}]}}
    httpx_mock.add_response(json={"items": [job]})
    res = job_get_all.sync(client=client, order=Order.ASC)
    assert len(res.items) == 1
    assert res.items[0].status.data_sync[0].status.progress[0].notebook_volume is UNSET
    assert "order=asc" in str(httpx_mock.get_request().url).lower()


def test_order_none_is_dropped(httpx_mock, client):
    httpx_mock.add_response(json={"items": []})
    job_get_all.sync(client=client, order=None)  # type: ignore[arg-type]
    assert "order" not in str(httpx_mock.get_request().url)


def test_iter_items_walks_all_pages(httpx_mock, client):
    from ovhai.pagination import iter_items

    def page(n, ids):
        return {"items": [{"id": i} for i in ids], "metadata": {"currentPage": n, "pageCount": 2, "total": 3}}

    a, b, c = (f"00000000-0000-0000-0000-00000000000{i}" for i in (1, 2, 3))
    httpx_mock.add_response(json=page(1, [a, b]))
    httpx_mock.add_response(json=page(2, [c]))
    ids = [str(j.id) for j in iter_items(job_get_all.sync_detailed, client=client)]
    assert ids == [a, b, c]
    assert "page=2" in str(httpx_mock.get_requests()[1].url)


# --- upstream PR #1: GET /v1/capabilities/quota returns one object (not a list) when there is one project
@pytest.mark.parametrize("payload", [{"resources": {"CPU": 4000, "GPU": 200}, "storage": "10"},
                                     [{"resources": {"CPU": 4000, "GPU": 200}, "storage": "10"}]])
def test_capabilities_quota_object_or_list(httpx_mock, client, payload):
    from ovhai.api.capabilities import get_v1_capabilities_quota

    httpx_mock.add_response(json=payload)
    res = get_v1_capabilities_quota.sync(client=client)
    assert isinstance(res, list) and res[0].resources["CPU"] == 4000


# --- upstream PR #2: "gpuInformation": null in a flavor
def test_flavor_with_null_gpu_information(httpx_mock, client):
    from ovhai.api.capabilities import get_v1_capabilities_flavor

    httpx_mock.add_response(json=[{"id": "ovh-cpu", "gpuInformation": None}])
    res = get_v1_capabilities_flavor.sync(client=client)
    assert res[0].id == "ovh-cpu" and res[0].gpu_information is UNSET
