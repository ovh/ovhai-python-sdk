"""AI Deploy end-to-end (one small CPU replica, always force-deleted at the end)."""
import httpx
import pytest

from ovhai.api.app import (
    app_cli_command, app_edit, app_edit_label, app_restart_policy, app_update_image, app_log, app_start, app_stop, app_update, delete_v1_app_id,
    get_v1_app, get_v1_app_id, post_v1_app,
)
from ovhai.models import (
    AppSpec, AppUpdate, AppUpdateRequest, AppUpdateImageSpec, LabelUpdate, RestartPolicy, Resources, ScalingStrategy,
    FixedScalingStrategy,
)

from .helpers import ok, unique, wait_gone, wait_state

pytestmark = pytest.mark.write


def test_app_lifecycle(client):
    spec = AppSpec(
        name=unique("app"),
        image="nginxinc/nginx-unprivileged:alpine",  # listens on 8080, runs as non-root
        default_http_port=8080,
        unsecure_http=True,
        resources=Resources(cpu=1, gpu=0),
        scaling_strategy=ScalingStrategy(fixed=FixedScalingStrategy(replicas=1)),
    )
    created = ok(post_v1_app.sync_detailed(client=client, body=spec)).parsed
    app_id = created.id
    get = lambda: get_v1_app_id.sync(id=app_id, client=client)  # noqa: E731
    try:
        cmd = ok(app_cli_command.sync_detailed(client=client, body=created.spec)).parsed
        assert cmd.command.startswith("ovhai app run")

        app = wait_state(get, {"RUNNING"})
        # the deployed app really answers
        r = httpx.get(app.status.url, timeout=30, follow_redirects=True)
        assert r.status_code == 200 and "nginx" in r.text.lower()

        assert ok(app_log.sync_detailed(id=app_id, client=client)).content is not None

        ok(app_stop.sync_detailed(id=app_id, client=client))
        wait_state(get, {"STOPPED"})

        ok(app_edit_label.sync_detailed(id=app_id, client=client, body=LabelUpdate(name="phase", value="stopped")))
        assert get().spec.labels["phase"] == "stopped"

        # `defaultHttpPort` was missing from the CLI `app update`
        ok(app_update.sync_detailed(id=app_id, client=client, body=AppUpdateRequest(app_update=AppUpdate(default_http_port=8081))))
        assert get().spec.default_http_port == 8081
        ok(app_update.sync_detailed(id=app_id, client=client, body=AppUpdateRequest(app_update=AppUpdate(default_http_port=8080))))
        assert get().spec.default_http_port == 8080

        ok(app_restart_policy.sync_detailed(id=app_id, client=client, body=RestartPolicy(enabled=True, max_attempts=3)))
        assert get().spec.restart_on_failure.max_attempts == 3

        ok(app_edit.sync_detailed(id=app_id, client=client,
                                  body=ScalingStrategy(fixed=FixedScalingStrategy(replicas=1))))

        ok(app_update_image.sync_detailed(id=app_id, client=client, body=AppUpdateImageSpec(
            url="nginxinc/nginx-unprivileged:stable-alpine")))
        assert get().spec.image == "nginxinc/nginx-unprivileged:stable-alpine"

        assert app_id in {a.id for a in get_v1_app.sync(client=client).items}

        ok(app_start.sync_detailed(id=app_id, client=client))
        wait_state(get, {"RUNNING", "SCALING"})
    finally:
        delete_v1_app_id.sync_detailed(id=app_id, client=client, force=True)
    wait_gone(lambda: get_v1_app_id.sync_detailed(id=app_id, client=client))
