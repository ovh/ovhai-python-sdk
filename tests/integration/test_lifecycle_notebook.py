"""AI Notebooks end-to-end (creates a small CPU notebook, always force-deleted at the end)."""
import time

import pytest

from ovhai.api.capabilities import get_v1_capabilities_notebook_framework as frameworks
from ovhai.api.me import me
from ovhai.api.notebook import (
    notebook_cli_command, notebook_delete, notebook_edit, notebook_edit_label, notebook_get,
    notebook_get_all, notebook_log, notebook_new, notebook_restart, notebook_start, notebook_stop,
)
from ovhai.models import (
    LabelUpdate, NotebookEnv, NotebookSpec, NotebookSpecUpdate, PublicGitVolumeSource, Resources, Volume,
    VolumePermission,
)

from .helpers import ok, unique, wait_gone, wait_state

pytestmark = pytest.mark.write


def test_notebook_lifecycle(client):
    assert me.sync(client=client).name  # token is valid

    fw = next(f for f in frameworks.sync(client=client) if f.id == "sklearn")  # CPU framework
    spec = NotebookSpec(
        name=unique("nb"),
        env=NotebookEnv(editor_id="jupyterlab", framework_id=fw.id, framework_version=fw.versions[0]),
        resources=Resources(cpu=1, gpu=0),
        labels=NotebookSpec.from_dict({"labels": {"suite": "sdk-it"}}).labels,
        timeout_auto_restart=False,
        volumes=[Volume(mount_path="/workspace/sdk", permission=VolumePermission.RO, cache=False,
                        public_git=PublicGitVolumeSource(url="https://github.com/ovh/ovhai-python-sdk.git"))],
    )
    created = ok(notebook_new.sync_detailed(client=client, body=spec)).parsed
    nb_id = created.id
    get = lambda: notebook_get.sync(id=nb_id, client=client)  # noqa: E731
    try:
        # the spec returned by the API (workspace volume has internal=true) must produce a CLI command
        cmd = ok(notebook_cli_command.sync_detailed(client=client, body=created.spec)).parsed
        assert cmd.command.startswith("ovhai notebook run")

        nb = wait_state(get, {"RUNNING"})
        assert nb.status.url

        logs = ok(notebook_log.sync_detailed(id=nb_id, client=client))
        assert logs.content is not None

        ok(notebook_stop.sync_detailed(id=nb_id, client=client))
        wait_state(get, {"STOPPED"})

        ok(notebook_edit_label.sync_detailed(id=nb_id, client=client, body=LabelUpdate(name="phase", value="stopped")))
        assert get().spec.labels["phase"] == "stopped"
        ok(notebook_edit_label.sync_detailed(id=nb_id, client=client, body=LabelUpdate(name="phase", value=None)))
        assert "phase" not in (get().spec.labels or {})

        # patch (notebook must be STOPPED). timeoutAutoRestart was once silently ignored.
        ok(notebook_edit.sync_detailed(id=nb_id, client=client, body=NotebookSpecUpdate(
            timeout_auto_restart=True, unsecure_http=True, resources=Resources(cpu=2, gpu=0))))
        spec_now = get().spec
        assert spec_now.timeout_auto_restart is True
        assert spec_now.unsecure_http is True
        assert spec_now.resources.cpu == 2

        assert nb_id in {n.id for n in notebook_get_all.sync(client=client).items}
    finally:
        notebook_delete.sync_detailed(id=nb_id, client=client, force=True)
    wait_gone(lambda: notebook_get.sync_detailed(id=nb_id, client=client))


# A notebook stopped right after its first RUNNING fails to start again on the platform
# (`mv: inter-device move failed: '/.workspace/.conda' to '/workspace/.conda'`, also with the official CLI):
# its workspace is not fully initialised yet. 90 s of warm-up is enough (verified on GRA, 2026-12).
WARM_UP = 90


def test_notebook_stop_start_restart(client):
    fw = next(f for f in frameworks.sync(client=client) if f.id == "sklearn")
    spec = NotebookSpec(
        name=unique("nbrs"),
        env=NotebookEnv(editor_id="jupyterlab", framework_id=fw.id, framework_version=fw.versions[0]),
        resources=Resources(cpu=1, gpu=0),
    )
    nb_id = ok(notebook_new.sync_detailed(client=client, body=spec)).parsed.id
    get = lambda: notebook_get.sync(id=nb_id, client=client)  # noqa: E731
    try:
        wait_state(get, {"RUNNING"})
        time.sleep(WARM_UP)
        ok(notebook_restart.sync_detailed(id=nb_id, client=client))  # restart of a RUNNING notebook
        time.sleep(20)
        wait_state(get, {"RUNNING"})
        ok(notebook_stop.sync_detailed(id=nb_id, client=client))
        wait_state(get, {"STOPPED"})
        ok(notebook_start.sync_detailed(id=nb_id, client=client))
        wait_state(get, {"RUNNING"})
    finally:
        notebook_delete.sync_detailed(id=nb_id, client=client, force=True)
    wait_gone(lambda: notebook_get.sync_detailed(id=nb_id, client=client))
