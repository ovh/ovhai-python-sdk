"""Regression: POST /v1/notebook/command with the spec of an EXISTING notebook.

Used to fail with `... volumes[0].VolumeSource.dataStore.internal should not be set`
because the read-only `internal` flag was sent back.
"""
import pytest

from ovhai.api.notebook import notebook_cli_command, notebook_get_all
from ovhai.models import CLICommand


def test_command_from_existing_notebook_spec(client):
    nbs = notebook_get_all.sync(client=client)
    if not nbs or not nbs.items:
        pytest.skip("no notebook in this project")
    spec = next((n.spec for n in nbs.items if n.spec), None)
    assert spec is not None
    r = notebook_cli_command.sync_detailed(client=client, body=spec)
    assert r.status_code == 200, r.content[:500]
    assert isinstance(r.parsed, CLICommand)
    assert r.parsed.command.startswith("ovhai")
