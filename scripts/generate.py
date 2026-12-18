#!/usr/bin/env python3
"""Regenerate the ``ovhai`` package from ``spec/swagger.json``.

Usage:  python scripts/generate.py [--spec spec/swagger.json]

Pipeline:
  1. patch the OpenAPI spec (SPEC_FIXES below) into a temporary file,
  2. run openapi-python-client (pinned in scripts/requirements-gen.txt),
  3. post-process the generated code (POST_FIXES below),
  4. replace the ``ovhai/`` package (``ovhai/setup.py`` is kept).

Every manual deviation from the raw generator output lives in this file, so
that a regeneration never silently loses a fix.
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KEEP = {"setup.py", "pagination.py"}  # files of ovhai/ that are not generated


# --------------------------------------------------------------------------- spec fixes
def _nullable_refs(node) -> None:
    """OpenAPI 3.0: ``nullable`` next to a ``$ref`` is ignored by the generator, so
    ``from_dict`` crashes on ``null``. Rewrite it as ``allOf: [$ref]`` + ``nullable``."""
    if isinstance(node, dict):
        if "$ref" in node and node.get("nullable") is True:
            node["allOf"] = [{"$ref": node.pop("$ref")}]
        for v in node.values():
            _nullable_refs(v)
    elif isinstance(node, list):
        for v in node:
            _nullable_refs(v)


def fix_spec(spec: dict) -> dict:
    schemas = spec["components"]["schemas"]
    # The API returns null for the volumes of a DataSyncProgress that don't apply
    # (e.g. no notebookVolume/appVolume when listing jobs): from_dict() crashed on None.
    for field in ("appVolume", "jobVolume", "notebookVolume"):
        schemas["DataSyncProgress"]["properties"][field]["nullable"] = True
    _nullable_refs(spec)
    # PUT /v1/app/{id}: the spec nests AppUpdate in AppUpdateIdAndSpec inside `appUpdate`, i.e. two levels
    # (`{"appUpdate": {"appUpdate": {...}, "id": ...}}`); the API rejects the inner `appUpdate`
    # (`unknown field "appUpdate"`). Real shape: `{"appUpdate": {<AppUpdate fields>}}`.
    schemas["AppUpdateRequest"]["properties"]["appUpdate"] = {"$ref": "#/components/schemas/AppUpdate"}
    # PUT /v1/app/{id}/image: the spec wraps the url in {"id", "spec": {"url"}}; the API expects {"url": ...}.
    spec["paths"]["/v1/app/{id}/image"]["put"]["requestBody"]["content"]["application/json"]["schema"] = {
        "$ref": "#/components/schemas/AppUpdateImageSpec"
    }
    # NotebookStatus.state is declared integer, the API returns "RUNNING", "STOPPED"...
    schemas["NotebookStatus"]["properties"]["state"] = {"type": "string", "readOnly": True, "format": "string"}
    # `statusState` filters are declared as int32 arrays, the API expects state names ("RUNNING"...)
    # (integers are silently accepted and match nothing).
    for item in spec["paths"].values():
        for op in item.values():
            for prm in op.get("parameters", []) if isinstance(op, dict) else []:
                if prm.get("name") == "statusState":
                    prm["schema"]["items"] = {"type": "string", "format": "string"}
    # Bad defaults: `timeout` default is the string '"604800"' (quotes included) and update
    # schemas must not send defaults (a PATCH of timeoutAutoRestart would also reset timeout...).
    schemas["JobSpec"]["properties"]["timeout"].pop("default", None)
    for prop in schemas["JobSpecUpdate"]["properties"].values():
        prop.pop("default", None)
    # The API does not always return fields the spec marks as required (e.g.
    # AutomaticScalingStrategy.cooldownPeriodSeconds): never fail while parsing a response.
    for sch in schemas.values():
        sch.pop("required", None)
    return spec


# --------------------------------------------------------------------------- post-generation fixes
UUID = re.compile(r"\b[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}\b")
AUTH = re.compile(r"AUTH_[0-9a-f]{32}")
TS = re.compile(r"from=\d{13}")


def anonymize(text: str) -> str:
    """Examples of the spec contain real-looking ids: zero them."""
    text = UUID.sub("00000000-0000-0000-0000-000000000000", text)
    text = AUTH.sub("AUTH_" + "0" * 32, text)
    return TS.sub("from=0000000000000", text)


UNKNOWN_ENUM = '''    @classmethod
    def _missing_(cls, value):
        if not isinstance(value, str):
            return None
        member = str.__new__(cls, value)
        member._name_ = value
        member._value_ = value
        return member

'''


def post_fix(pkg: Path) -> None:
    # `types.py` shadows the stdlib name when the package dir is on sys.path -> ovhai_types
    (pkg / "types.py").rename(pkg / "ovhai_types.py")
    for f in pkg.rglob("*.py"):
        t = f.read_text()
        n = re.sub(r"(from \.+)types import", r"\1ovhai_types import", t)
        n = anonymize(n)
        # tolerate order=None (e.g. coming from wrappers) on list endpoints
        n = n.replace("json_order = order.value\n", "json_order = order.value if order else None\n")
        # `internal` is read-only: sending it back (e.g. a volume copied from a GET) makes
        # POST /v1/{notebook,job,app}/command fail with "... .internal should not be set".
        if f.name == "data_store_volume_source.py":
            n = n.replace('        if internal is not UNSET:\n            field_dict["internal"] = internal\n', "")
        if f.parent.name == "models":
            # Be liberal in what we accept: the API sometimes returns `null` for fields the spec
            # does not declare nullable (e.g. Flavor.gpuInformation). Treat null as absent.
            n = n.replace("        d = dict(src_dict)\n", "        d = {k: v for k, v in src_dict.items() if v is not None}\n")
            # Unknown enum values (API evolves, spec lags: e.g. Me.role == "UNKNOWN") must not crash.
            if re.search(r"^class \w+\(str, Enum\):", n, re.M) and "_missing_" not in n:
                n = n.replace("    def __str__", UNKNOWN_ENUM + "    def __str__")
        if f.name == "get_v1_capabilities_quota.py":
            # spec: array of ProjectQuotas; the API returns a single object when there is one project
            # (same fix as https://github.com/ovh/ovhai-python-sdk/pull/1). Keep the documented list type.
            n = n.replace("        _response_200 = response.json()\n", "        _response_200 = response.json()\n        if not isinstance(_response_200, list):\n            _response_200 = [_response_200]\n")
        if n != t:
            f.write_text(n)


# --------------------------------------------------------------------------- main
def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--spec", default=str(ROOT / "spec/swagger.json"))
    args = ap.parse_args()
    exe = Path(sys.executable).parent / "openapi-python-client"
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "spec.json").write_text(json.dumps(fix_spec(json.loads(Path(args.spec).read_text()))))
        subprocess.run(
            [str(exe), "generate", "--path", str(tmp / "spec.json"), "--config", str(ROOT / "spec/config.yml"),
             "--meta", "none", "--output-path", str(tmp / "out")],
            check=True,
        )
        post_fix(tmp / "out")
        shutil.rmtree(tmp / "out" / ".ruff_cache", ignore_errors=True)
        (tmp / "out" / "py.typed").write_text("# Marker file for PEP 561\n")
        dest = ROOT / "ovhai"
        for p in dest.iterdir():
            if p.name not in KEEP:
                shutil.rmtree(p) if p.is_dir() else p.unlink()
        for p in (tmp / "out").iterdir():
            shutil.move(str(p), dest / p.name)


if __name__ == "__main__":
    main()
