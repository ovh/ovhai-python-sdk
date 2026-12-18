import time
import uuid

import pytest

PREFIX = "ovhai-sdk-it"


def unique(kind: str) -> str:
    return f"{PREFIX}-{kind}-{uuid.uuid4().hex[:6]}"


def wait_state(get, ok, *, timeout=900, every=10, bad=("FAILED", "ERROR", "SYNC_FAILED", "TIMEOUT")):
    """Poll `get()` (returns an object with .status.state) until its state is in `ok`."""
    deadline = time.time() + timeout
    state = None
    while time.time() < deadline:
        obj = get()
        state = str(obj.status.state)
        if state in ok:
            return obj
        if state in bad:
            pytest.fail(f"reached {state} while waiting for {ok}: {obj.status.info}")
        time.sleep(every)
    pytest.fail(f"timeout waiting for {ok}, last state {state}")


def wait_gone(get_detailed, *, timeout=600, every=10):
    deadline = time.time() + timeout
    while time.time() < deadline:
        if get_detailed().status_code == 404:
            return
        time.sleep(every)
    pytest.fail("resource still present after deletion")


def ok(resp, *codes):
    codes = codes or (200, 201, 202, 204)
    assert resp.status_code in codes, f"{resp.status_code}: {resp.content[:500]!r}"
    return resp


def swift_put(client, alias: str, container: str, name: str, data: bytes) -> None:
    """Upload one object to a Swift data store container using the SDK's `data/auth/{alias}` credentials."""
    import httpx

    from ovhai.api.data import get_v1_data_auth_alias

    props = get_v1_data_auth_alias.sync(alias=alias, client=client).additional_properties
    r = httpx.put(f"{props['url'].rstrip('/')}/{container}/{name}", content=data,
                  headers={"X-Auth-Token": props["token"]}, timeout=30)
    assert r.status_code in (201, 202), (r.status_code, r.text[:200])
