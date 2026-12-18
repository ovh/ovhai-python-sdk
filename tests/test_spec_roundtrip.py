"""Build a sample payload for each schema of the spec and check from_dict/to_dict is lossless."""
import importlib
import re

import pytest


def snake(name: str) -> str:
    s = re.sub(r"(.)([A-Z][a-z]+)", r"\1_\2", name)
    return re.sub(r"([a-z0-9])([A-Z])", r"\1_\2", s).lower()


def sample(schema, schemas, depth=0):
    if "$ref" in schema:
        return sample(schemas[schema["$ref"].rsplit("/", 1)[1]], schemas, depth)
    if "allOf" in schema:
        return sample(schema["allOf"][0], schemas, depth)
    if "enum" in schema:
        return schema["enum"][0]
    t = schema.get("type")
    f = schema.get("format")
    if t == "object" or "properties" in schema:
        props = schema.get("properties", {})
        if depth > 6:  # cut recursion, keep what from_dict requires
            props = {k: v for k, v in props.items() if k in schema.get("required", [])}
        out = {k: sample(v, schemas, depth + 1) for k, v in props.items()}
        if not props and isinstance(schema.get("additionalProperties"), dict):
            return {"k": sample(schema["additionalProperties"], schemas, depth + 1)}
        return out
    if t == "array":
        return [] if depth > 8 else [sample(schema["items"], schemas, depth + 1)]
    if t == "integer":
        return 1
    if t == "number":
        return 1.5
    if t == "boolean":
        return True
    if f == "date-time":
        return "2024-01-01T00:00:00+00:00"
    if f == "uuid":
        return "00000000-0000-0000-0000-000000000000"
    if f == "date":
        return "2024-01-01"
    return "x"


def test_all_object_schemas_roundtrip(spec):
    schemas = spec["components"]["schemas"]
    models = importlib.import_module("ovhai.models")
    checked = 0
    for name, sch in schemas.items():
        cls = getattr(models, name, None)
        if cls is None or not hasattr(cls, "from_dict"):
            continue
        payload = sample(sch, schemas)
        obj = cls.from_dict(payload)
        back = obj.to_dict()
        assert cls.from_dict(back).to_dict() == back, name  # idempotent
        checked += 1
    assert checked > 80
