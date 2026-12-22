# Contributing to ovhai-python-sdk
 
This project accepts contributions. In order to contribute, you should
pay attention to a few things:
 
1. your code must follow the coding style rules
2. your code must be unit-tested
3. your code must be documented
4. your work must be signed (see below)
5. you may contribute through GitHub Pull Requests
 
# Coding and documentation Style
 
##LANGUAGE_GUIDELINES##
 
# Working on the SDK

The package in `ovhai/` is **generated**, do not edit it by hand:

```
spec/swagger.json          OpenAPI specification of the OVHcloud AI API (GRA export)
spec/config.yml            configuration of the generator
scripts/generate.py        regenerates ovhai/ from the specification
ovhai/pagination.py        hand-written helper (kept by the generator)
tests/                     offline tests (tests/integration: tests against the real API)
```

Regenerate the SDK (the generator version is pinned in `scripts/requirements-gen.txt`):

```bash
python -m venv .venv-gen && .venv-gen/bin/pip install -r scripts/requirements-gen.txt
.venv-gen/bin/python scripts/generate.py            # or --spec path/to/new/swagger.json
```

The OpenAPI specification does not always describe what the API really does. Every deviation we had to work around
(request bodies, types, nullable or missing fields, defaults...) is a patch in `scripts/generate.py`, with a comment
explaining the observed API behavior. If you need to fix generated code, add the fix there, otherwise the next
regeneration silently drops it. Running the generator twice must give the same result.

# Tests

```bash
pip install -e . pytest pytest-httpx
pytest                                     # offline tests (models, requests, pagination)
```

The integration tests call the real API and are skipped without a token. They are grouped by product
(`tests/integration/test_lifecycle_*.py`); the ones that create resources are marked `write` and only run with
`OVHAI_ALLOW_WRITE=1`. They name their resources `ovhai-sdk-it-*` and delete them at the end, **but they create
billable resources**: use a dedicated project.

```bash
export OVHAI_TOKEN=...                                  # AI token (role ai_training_operator for the write tests)
export OVHAI_BASE_URL=https://gra.training.ai.cloud.ovh.net   # optional, this is the default (BHS: https://bhs...)
pytest -m integration tests/integration                  # read-only checks
OVHAI_ALLOW_WRITE=1 pytest -m integration tests/integration   # + notebooks, jobs, apps, volumes, data stores
```

Optional variables: `OVHAI_CLI_PARITY=1` (compare listings with the `ovhai` CLI, select the same region first with
`ovhai config set GRA`), `OVHAI_TEST_CONTAINER` (use an existing Object Storage container instead of a temporary one),
`OVHAI_ADMIN_TOKEN` (token and registry management routes, which refuse application tokens). Tokens are specific to a
region: use the admin token of the region set in `OVHAI_BASE_URL`, otherwise these tests fail with `401 invalid JWT token`.
For BHS, set `OVHAI_BASE_URL=https://bhs.training.ai.cloud.ovh.net` and `OVHAI_TEST_DATASTORE_ALIAS=BHS`.

# Submitting Modifications
 
The contributions should be submitted through Github Pull Requests
and follow the DCO which is defined below.
 
# Licensing for new files
 
ovhai-python-sdk is licensed under a Apache license. Anything
contributed to ovhai-python-sdk must be released under this license.
 
When introducing a new file into the project, please make sure it has a
copyright header making clear under which license it's being released.
 
# Developer Certificate of Origin (DCO)
 
To improve tracking of contributions to this project we will use a
process modeled on the modified DCO 1.1 and use a "sign-off" procedure
on patches that are being emailed around or contributed in any other
way.
 
The sign-off is a simple line at the end of the explanation for the
patch, which certifies that you wrote it or otherwise have the right
to pass it on as an open-source patch.  The rules are pretty simple:
if you can certify the below:
 
By making a contribution to this project, I certify that:
 
(a) The contribution was created in whole or in part by me and I have
    the right to submit it under the open source license indicated in
    the file; or
 
(b) The contribution is based upon previous work that, to the best of
    my knowledge, is covered under an appropriate open source License
    and I have the right under that license to submit that work with
    modifications, whether created in whole or in part by me, under
    the same open source license (unless I am permitted to submit
    under a different license), as indicated in the file; or
 
(c) The contribution was provided directly to me by some other person
    who certified (a), (b) or (c) and I have not modified it.
 
(d) The contribution is made free of any other party's intellectual
    property claims or rights.
 
(e) I understand and agree that this project and the contribution are
    public and that a record of the contribution (including all
    personal information I submit with it, including my sign-off) is
    maintained indefinitely and may be redistributed consistent with
    this project or the open source license(s) involved.
 
 
then you just add a line saying
 
    Signed-off-by: Random J Developer <random@example.org>
 
using your real name (sorry, no pseudonyms or anonymous contributions.)
