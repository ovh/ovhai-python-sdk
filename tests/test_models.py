"""Offline tests of the generated models."""
import importlib
import inspect
import pkgutil

import pytest

import ovhai.models as models_pkg
from ovhai.ovhai_types import Unset
from ovhai.models import DataStoreVolumeSource, DataSyncProgress, VolumeSource


def _all_model_classes():
    for m in pkgutil.iter_modules(models_pkg.__path__):
        mod = importlib.import_module(f"ovhai.models.{m.name}")
        for _, cls in inspect.getmembers(mod, inspect.isclass):
            if cls.__module__ == mod.__name__ and hasattr(cls, "from_dict"):
                yield cls


def test_every_module_imports():
    import ovhai.api as api_pkg

    for pkg in (models_pkg, api_pkg):
        for m in pkgutil.walk_packages(pkg.__path__, pkg.__name__ + "."):
            importlib.import_module(m.name)


def test_empty_object_roundtrip_for_all_models():
    # every property is optional in the API, except the `required` ones
    for cls in _all_model_classes():
        try:
            cls.from_dict({})
        except KeyError:
            continue  # model with required fields


def test_data_sync_progress_null_volumes():
    """Regression: listing jobs returns notebookVolume/appVolume = null."""
    p = DataSyncProgress.from_dict({"jobVolume": {"mountPath": "/x"}, "notebookVolume": None, "appVolume": None})
    assert isinstance(p.notebook_volume, Unset) and isinstance(p.app_volume, Unset)  # null == absent
    assert p.job_volume.mount_path == "/x"
    assert "notebookVolume" not in p.to_dict()


def test_unknown_enum_value_does_not_crash():
    from ovhai.models import MeRole

    assert MeRole("something_new") == "something_new"
    assert MeRole("administrator") is MeRole.ADMINISTRATOR


def test_missing_required_and_null_fields_are_tolerated():
    from ovhai.models import AutomaticScalingStrategy, Flavor

    AutomaticScalingStrategy.from_dict({})
    assert isinstance(Flavor.from_dict({"gpuInformation": None}).gpu_information, Unset)


def test_nullable_refs_accept_null():
    assert isinstance(VolumeSource.from_dict({"dataStore": None}).data_store, Unset)


def test_internal_flag_is_never_sent_back():
    """Regression: `internal` is read-only, sending it breaks POST /v1/notebook/command."""
    ds = DataStoreVolumeSource.from_dict({"alias": "GRA", "container": "c", "internal": True})
    assert ds.internal is True
    assert "internal" not in ds.to_dict()
