import json
from pathlib import Path

import pytest

SPEC = Path(__file__).resolve().parent.parent / "spec" / "swagger.json"


@pytest.fixture(scope="session")
def spec():
    return json.loads(SPEC.read_text())
