"""Every parameterless GET: must answer 2xx AND parse into the SDK models."""
import importlib

import pytest

ENDPOINTS = [
    "me.me",
    "notebook.notebook_get_all",
    "job.job_get_all",
    "app.get_v1_app",
    "volume.get_v1_volume",
    "token.token_get_all",
    "registry.registry_get_all",
    "image.get_v1_image",
    "framework.get_v1_framework",
    "data.get_v1_data",
    "qpu_flavor.get_v1_qpu",
    "qpu_flavor_capabilities.get_v1_capabilities_qpu_flavor",
    "qpu_flavor_capabilities_deprecated.get_v1_capabilities_qpu",
    "capabilities.get_v1_capabilities_flavor",
    "capabilities.get_v1_capabilities_preset",
    "capabilities.get_v1_capabilities_quota",
    "capabilities.get_v1_capabilities_job_image",
    "capabilities.get_v1_capabilities_app_image",
    "capabilities.get_v1_capabilities_notebook_editor",
    "capabilities.get_v1_capabilities_notebook_framework",
    "capabilities.capabilities_get_project_notebook_workspace_retention_policy",
    "deprecated_capabilities.get_v1_notebook_capabilities_editor",
    "deprecated_capabilities.get_v1_notebook_capabilities_framework",
]


@pytest.mark.parametrize("path", ENDPOINTS)
def test_get_parses(client, path):
    group, name = path.split(".")
    mod = importlib.import_module(f"ovhai.api.{group}.{name}")
    r = mod.sync_detailed(client=client)
    if r.status_code in (401, 403):
        pytest.skip(f"{path}: not allowed for this token ({r.status_code})")
    assert 200 <= r.status_code < 300, f"{path}: {r.status_code} {r.content[:300]!r}"
    assert r.parsed is not None, f"{path}: response not parsed ({r.content[:300]!r})"
    # to_dict must also work on what we parsed
    if hasattr(r.parsed, "to_dict"):
        r.parsed.to_dict()


def test_unknown_fields_are_not_lost(client):
    """The SDK must not drop fields the API returns (spec drift detector)."""
    from ovhai.api.me import me

    r = me.sync_detailed(client=client)
    import json

    raw = json.loads(r.content)
    assert set(raw) <= set(r.parsed.to_dict()), set(raw) - set(r.parsed.to_dict())
