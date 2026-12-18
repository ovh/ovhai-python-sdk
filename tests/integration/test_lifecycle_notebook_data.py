"""Notebook data synchronisation (push-data / pull-data), backups, forks, retention policy.

pull-data  : always tested, from a public Git volume (no storage needed).
push-data  : to a temporary Object Storage container (fixture `container`, created and deleted by the test).
"""
import time

import pytest

from ovhai.api.notebook import (
    notebook_create_from_backup, notebook_data_sync, notebook_delete, notebook_get, notebook_get_backup,
    notebook_get_notebook_workspace_retention_policy, notebook_list_backup, notebook_new, notebook_stop,
    notebook_update_notebook_workspace_retention_policy,
)
from ovhai.api.capabilities import get_v1_capabilities_notebook_framework as frameworks
from ovhai.models import (
    DataStoreVolumeSource, DataSyncSpec, DataSyncSpecDirection, NotebookEnv, NotebookSpec, PublicGitVolumeSource,
    Resources, UpdateNotebookWorkspaceRetentionPolicyRequest, Volume, VolumePermission,
)
from ovhai.pagination import iter_items

from .helpers import ok, unique, wait_gone, wait_state

pytestmark = pytest.mark.write


def _sync_and_wait(client, nb_id, get, volume_id, direction, timeout=300):
    ok(notebook_data_sync.sync_detailed(
        notebook_id=nb_id, client=client, body=DataSyncSpec(direction=direction, volume=volume_id, manual=True)))
    deadline = time.time() + timeout
    while time.time() < deadline:
        syncs = [s for s in (get().status.data_sync or []) if s.spec and str(s.spec.direction) == direction.value]
        if syncs:
            state = str(syncs[-1].status.state)
            if state == "DONE":
                return syncs[-1]
            assert state not in ("FAILED", "ERROR", "SYNC_FAILED"), syncs[-1].status.info
        time.sleep(5)
    pytest.fail(f"{direction.value} did not finish in {timeout}s")


def test_notebook_data_backup_fork_retention(client, container):
    ALIAS, CONTAINER = container
    fw = next(f for f in frameworks.sync(client=client) if f.id == "sklearn")
    volumes = [Volume(mount_path="/workspace/sdk", permission=VolumePermission.RO, cache=False,
                      public_git=PublicGitVolumeSource(url="https://github.com/ovh/ovhai-python-sdk.git"))]
    if CONTAINER:
        volumes.append(Volume(mount_path="/workspace/out", permission=VolumePermission.RWD, cache=False,
                              data_store=DataStoreVolumeSource(alias=ALIAS, container=CONTAINER, prefix="sdk-it/")))
    spec = NotebookSpec(
        name=unique("nbdata"),
        env=NotebookEnv(editor_id="jupyterlab", framework_id=fw.id, framework_version=fw.versions[0]),
        resources=Resources(cpu=1, gpu=0), volumes=volumes)
    nb_id = ok(notebook_new.sync_detailed(client=client, body=spec)).parsed.id
    get = lambda: notebook_get.sync(id=nb_id, client=client)  # noqa: E731
    forked_id = None
    try:
        nb = wait_state(get, {"RUNNING"})
        by_path = {v.mount_path: v for v in nb.status.volumes}

        # pull-data (Git -> notebook)
        _sync_and_wait(client, nb_id, get, by_path["/workspace/sdk"].id, DataSyncSpecDirection.PULL)

        # push-data (notebook -> Object Storage), only if a container was given
        if CONTAINER:
            _sync_and_wait(client, nb_id, get, by_path["/workspace/out"].id, DataSyncSpecDirection.PUSH)

        # retention policy of the workspace backups
        pol = notebook_get_notebook_workspace_retention_policy.sync(id=str(nb_id), client=client)
        assert pol is not None and pol.retained_number is not None
        ok(notebook_update_notebook_workspace_retention_policy.sync_detailed(
            id=nb_id, client=client,
            body=UpdateNotebookWorkspaceRetentionPolicyRequest(retained_number=pol.retained_number)))

        time.sleep(90)  # warm-up: see WARM_UP in test_lifecycle_notebook.py
        # stopping a notebook creates a backup of its workspace
        ok(notebook_stop.sync_detailed(id=nb_id, client=client))
        wait_state(get, {"STOPPED"})
        deadline, backups = time.time() + 300, []
        while not backups and time.time() < deadline:
            backups = list(iter_items(notebook_list_backup.sync_detailed, id=nb_id, client=client))
            time.sleep(5) if not backups else None
        assert backups, "no backup after stopping the notebook"
        b = notebook_get_backup.sync(id=nb_id, backup_id=backups[0].id, client=client)
        assert b.id == backups[0].id

        # fork a new notebook from the backup
        forked = ok(notebook_create_from_backup.sync_detailed(id=nb_id, backup_id=b.id, client=client)).parsed
        forked_id = forked.id
        assert forked_id != nb_id
    finally:
        for i in (forked_id, nb_id):
            if i:
                notebook_delete.sync_detailed(id=i, client=client, force=True)
    for i in (forked_id, nb_id):
        if i:
            wait_gone(lambda i=i: notebook_get.sync_detailed(id=i, client=client))
