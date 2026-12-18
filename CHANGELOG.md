# Changelog

## 0.2.0rc1 (unreleased)

Full regeneration from the current OVHcloud AI API spec (`spec/swagger.json`) with
`openapi-python-client` 0.28.4. Run `python scripts/generate.py` to regenerate;
all manual fixes live in that script.

### New
- API groups: `data`, `qpu_flavor`, `qpu_flavor_capabilities`(+`_deprecated`).
- Notebook: `notebook_restart`, `notebook_log`, workspace retention policy routes.
- App: `app_restart_policy`. Volume: `patch_v1_volume_id_migrate`.
- Offline test-suite (`pytest`).

### Fixed
- Spec/API mismatches found by running every product end to end (all patched in `scripts/generate.py`):
  `PUT /v1/app/{id}` and `PUT /v1/app/{id}/image` request bodies, `NotebookStatus.state` (string, not int),
  `statusState` filters (state names), `JobSpec.timeout` default (`'"604800"'`), defaults of `JobSpecUpdate`
  (a patch reset other fields), `GET /v1/capabilities/quota` returning one object (upstream PR #1),
  `Flavor.gpuInformation: null` (upstream PR #2), unknown enum values (`/v1/me` returns `role: "UNKNOWN"`),
  fields marked required that the API omits.
- `ovhai.pagination.iter_items` walks paginated lists (jobs, notebooks, apps, volumes, tokens, registries).
- `DataSyncProgress` (and every nullable `$ref`, e.g. `VolumeSource.dataStore`) now accepts `null`.
- Read-only `internal` flag of data-store volumes is no longer sent back in requests
  (caused `... .internal should not be set` on `POST /v1/notebook/command`).

### Breaking
- Python >= 3.10, httpx 0.23-0.28.
- Models removed/renamed: `AppUpdateImage` -> `AppUpdateImageRequest`, `Role` -> `MeRole`,
  `StoreOwner` -> `DataStoreOwner`, `StoreType` -> `DataStoreType`, `CreateVolume` -> `UserVolumeCreate`,
  `ScalingResourceType` -> `AutomaticScalingStrategyResourceType`, `PrivateSwiftVolumeSource`, `ProductType`,
  `ImageMirrorState` removed.
- `AppUpdateRequest` now wraps `AppUpdate` directly (`app_update`), `app_update_image` takes `AppUpdateImageSpec`.
- Ids are `uuid.UUID` objects in models; documented error responses are parsed into `Error`.
