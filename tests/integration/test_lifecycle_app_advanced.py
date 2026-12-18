"""AI Deploy beyond the basic cycle: volume + data sync, probes, deployment strategy, automatic scaling, logs.

One app serves `/workspace/data` (python http.server) from an Object Storage container (temporary, see fixture `container`).
We change the object, `pull-data` it into the running app and check that the HTTP answer changes.
"""
import time

import httpx
import pytest

from ovhai.api.app import app_edit, app_log, delete_v1_app_id, get_v1_app_id, post_v1_app, post_v1_app_app_id_datasync
from ovhai.models import (
    AppDeploymentStrategy, AppSpec, AutomaticScalingStrategy, AutomaticScalingStrategyResourceType,
    DataStoreVolumeSource, DataSyncSpec, DataSyncSpecDirection, FixedScalingStrategy, Probe, Resources,
    ScalingStrategy, Volume, VolumePermission, VolumeSource,
)

from .helpers import ok, swift_put, unique, wait_gone, wait_state

pytestmark = pytest.mark.write


def _get_text(url: str, expected: str, timeout=180) -> str:
    deadline, last = time.time() + timeout, ""
    while time.time() < deadline:
        try:
            last = httpx.get(url, timeout=15, follow_redirects=True).text
            if expected in last:
                return last
        except httpx.HTTPError as e:  # replica/route not ready yet
            last = repr(e)
        time.sleep(5)
    pytest.fail(f"{url} never served {expected!r}; last answer: {last[:200]}")


def test_app_volume_sync_probes_scaling(client, container):
    alias, bucket = container
    swift_put(client, alias, bucket, "sdk-it/index.html", b"<html>hello-v1-sdk-it</html>")

    probe = Probe(path="/", port=8080, initial_delay_seconds=5, period_seconds=10, failure_threshold=5)
    spec = AppSpec(
        name=unique("appadv"),
        image="python:3.12-alpine",
        command=["python", "-m", "http.server", "8080", "--directory", "/workspace/data"],
        default_http_port=8080,
        unsecure_http=True,
        resources=Resources(cpu=1, gpu=0),
        scaling_strategy=ScalingStrategy(fixed=FixedScalingStrategy(replicas=1)),
        probe=probe,
        liveness_probe=Probe(path="/", port=8080, initial_delay_seconds=30, period_seconds=20, failure_threshold=5),
        deployment_strategy=AppDeploymentStrategy(max_surge="1", max_unavailable="0", progress_deadline_seconds=900),
        volumes=[Volume(mount_path="/workspace/data", permission=VolumePermission.RO, cache=False,
                        volume_source=VolumeSource(
                            data_store=DataStoreVolumeSource(alias=alias, container=bucket, prefix="sdk-it/")))],
    )
    created = ok(post_v1_app.sync_detailed(client=client, body=spec)).parsed
    app_id = created.id
    get = lambda: get_v1_app_id.sync(id=app_id, client=client)  # noqa: E731
    try:
        # probes and deployment strategy are stored as sent
        sent = get().spec
        assert sent.probe.path == "/" and sent.probe.period_seconds == 10
        assert sent.liveness_probe.initial_delay_seconds == 30
        assert sent.deployment_strategy.max_surge == "1" and sent.deployment_strategy.max_unavailable == "0"

        app = wait_state(get, {"RUNNING"}, timeout=900)
        _get_text(app.status.url, "hello-v1-sdk-it")  # data was pulled from the container at start

        # new content in the container -> pull-data -> the running app serves it
        swift_put(client, alias, bucket, "sdk-it/index.html", b"<html>hello-v2-sdk-it</html>")
        vol = next(v for v in get().status.volumes if v.mount_path == "/workspace/data")
        ok(post_v1_app_app_id_datasync.sync_detailed(
            app_id=app_id, client=client,
            body=DataSyncSpec(direction=DataSyncSpecDirection.PULL, volume=vol.id, manual=True)))
        _get_text(get().status.url, "hello-v2-sdk-it")

        # logs: paginated endpoint
        logs = ok(app_log.sync_detailed(id=app_id, client=client, page=1, size=50, tail=20))
        assert logs.content

        # fixed -> automatic scaling, then back
        ok(app_edit.sync_detailed(id=app_id, client=client, body=ScalingStrategy(automatic=AutomaticScalingStrategy(
            replicas_min=1, replicas_max=2, resource_type=AutomaticScalingStrategyResourceType.CPU,
            average_usage_target=80, cooldown_period_seconds=60))))
        auto = get().spec.scaling_strategy.automatic
        assert (auto.replicas_min, auto.replicas_max, str(auto.resource_type)) == (1, 2, "CPU")
        ok(app_edit.sync_detailed(id=app_id, client=client, body=ScalingStrategy(fixed=FixedScalingStrategy(replicas=1))))
        assert get().spec.scaling_strategy.fixed.replicas == 1
    finally:
        delete_v1_app_id.sync_detailed(id=app_id, client=client, force=True)
    wait_gone(lambda: get_v1_app_id.sync_detailed(id=app_id, client=client))
