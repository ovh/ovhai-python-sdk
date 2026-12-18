"""AI Training end-to-end (small CPU job, always force-deleted at the end)."""
import pytest

from ovhai.api.job import (
    job_cli_command, job_delete, job_edit, job_edit_label, job_get, job_get_all, job_kill, job_log, job_new,
    job_start,
)
from ovhai.models import Env, JobSpec, JobSpecUpdate, LabelUpdate, Resources

from .helpers import ok, unique, wait_gone, wait_state

pytestmark = pytest.mark.write


def test_job_lifecycle(client):
    # `timeout` deliberately omitted: the default must not be a malformed value
    spec = JobSpec(
        name=unique("job"),
        image="alpine:3.20",
        command=["sh", "-c", "echo hello-from-sdk-it; sleep 600"],
        env_vars=[Env(name="FOO", value="bar")],
        resources=Resources(cpu=1, gpu=0),
    )
    created = ok(job_new.sync_detailed(client=client, body=spec)).parsed
    job_id = created.id
    get = lambda: job_get.sync(id=job_id, client=client)  # noqa: E731
    try:
        cmd = ok(job_cli_command.sync_detailed(client=client, body=created.spec)).parsed
        assert cmd.command.startswith("ovhai job run")

        wait_state(get, {"RUNNING"})
        logs = ok(job_log.sync_detailed(id=job_id, client=client))
        assert b"hello-from-sdk-it" in logs.content

        ok(job_kill.sync_detailed(id=job_id, client=client))
        wait_state(get, {"INTERRUPTED", "DONE"})

        ok(job_edit_label.sync_detailed(id=job_id, client=client, body=LabelUpdate(name="phase", value="killed")))
        assert get().spec.labels["phase"] == "killed"
        ok(job_edit_label.sync_detailed(id=job_id, client=client, body=LabelUpdate(name="phase", value=None)))
        assert "phase" not in (get().spec.labels or {})

        ok(job_edit.sync_detailed(id=job_id, client=client, body=JobSpecUpdate(timeout="3600", timeout_auto_restart=True)))
        spec_now = get().spec
        assert str(spec_now.timeout) == "3600" and spec_now.timeout_auto_restart is True

        assert job_id in {j.id for j in job_get_all.sync(client=client).items}

        ok(job_start.sync_detailed(id=job_id, client=client))
        wait_state(get, {"RUNNING"})
    finally:
        job_delete.sync_detailed(id=job_id, client=client, force=True)
    wait_gone(lambda: job_get.sync_detailed(id=job_id, client=client))
