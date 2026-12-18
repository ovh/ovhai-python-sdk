"""Compare SDK listings with the official CLI (needs `ovhai` logged in on the same project)."""
import json
import os
import shutil
import subprocess

import pytest

from ovhai.api.capabilities import get_v1_capabilities_flavor
from ovhai.api.job import job_get_all
from ovhai.api.notebook import notebook_get_all
from ovhai.pagination import iter_items

pytestmark = pytest.mark.skipif(
    shutil.which("ovhai") is None or os.environ.get("OVHAI_CLI_PARITY") != "1",
    reason="opt-in: set OVHAI_CLI_PARITY=1 after selecting the same region as OVHAI_BASE_URL (`ovhai config set GRA`)",
)


def cli(*args):
    token = os.environ["OVHAI_TOKEN"]  # same identity as the SDK (local process only)
    p = subprocess.run(["ovhai", *args, "--token", token, "-o", "json"], capture_output=True, text=True, timeout=120)
    if p.returncode:
        pytest.skip(f"CLI not usable (wrong region?): {p.stderr[:200]}")
    return json.loads(p.stdout)


def test_notebook_ids(client):
    sdk = {str(n.id) for n in (notebook_get_all.sync(client=client).items or [])}
    assert sdk == {n["id"] for n in cli("notebook", "list")}


def test_job_ids(client):
    sdk = {str(j.id) for j in iter_items(job_get_all.sync_detailed, client=client)}
    assert sdk == {j["id"] for j in cli("job", "list", "--all")}


def test_flavors(client):
    sdk = {f.id for f in get_v1_capabilities_flavor.sync(client=client)}
    assert sdk == {f["id"] for f in cli("capabilities", "flavor", "list")}
