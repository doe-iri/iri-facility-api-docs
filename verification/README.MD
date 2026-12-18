# API Verification with Schemathesis + Pytest

This repository provides a **minimal, self-contained API verification harness** built on top of:

- **Schemathesis** for OpenAPI-driven test generation
- **Pytest** as the execution engine
- **pytest-html** for a portable HTML report

The goal is simple:  
**given an OpenAPI schema, automatically exercise all endpoints and validate that the API behaves sanely** — without writing hand-crafted tests.

This is intentionally lightweight and script-driven rather than a full test framework.

---

## What This Does

- Loads an OpenAPI schema (from a URL or a local file)
- Generates test cases for every operation defined in the schema
- Sends real HTTP requests to the API
- Validates responses against the OpenAPI contract
- Produces a single self-contained HTML report
- In addition to runtime API validation, the validator can perform a specification compliance check (see Compliance verification)

---

## Bootstrap

Create and populate a virtual environment:

```bash
./bootstrap.sh
```

This will:

- Create a `.venv` directory if missing
- Install all required dependencies from requirements.txt

Activate it manually with:

```bash
source .venv/bin/activate
```

## How to pass Auth token

Tool expects environment variable `IRI_API_TOKEN`, that will be used by Schemathesis `curl -H 'Authorization: Bearer <IRI_API_TOKEN>` ...

---

## Running the Validator

The validator is a **standalone Python script** that internally runs pytest.

### Default (local API)

```bash
python api-validator.py
```

Defaults:

- Base URL: `http://localhost:8000/`
- Schema URL: `http://localhost:8000/openapi.json`
- Report Name: `schemathesis-report`

---

### Custom Base URL

```bash
python api-validator.py --baseurl https://iri.example.org
```

This automatically resolves the schema as:
```
https://example.org/openapi.json
```

---

### Compliance verification

```bash
python api-validator.py --checkspeccompliance --official-schema ../specification-v1/openapi/all_spec_v1.yaml
```

The validator will do:

- Loads the official IRI OpenAPI spec (as file yaml/json)
- Fetches the facility’s live OpenAPI spec (localhost:8000)
- Compares operations by operationId
- Generate and print the report

Report states:

- **PASSED** - Operation exists in official and facility specs
- **FAILED** - Operation exists in official spec but is missing in facility spec
- **WARNING** - Operation exists in facility spec but not in official spec (extension, custom apis)

Example output:

```text
Found in facility spec:
-------------------------------------------------
spec_compliance::[GET /api/v1/account/capabilities] PASSED
spec_compliance::[GET /api/v1/account/capabilities/{capability_id}] PASSED
spec_compliance::[GET /api/v1/facility] PASSED
spec_compliance::[GET /api/v1/status/incidents/{incident_id}] PASSED
-------------------------------------------------

Not found in facility spec:
-------------------------------------------------
spec_compliance::[GET /api/v1/status/events/{event_id}] FAILED (missing operationId: getEvent)
spec_compliance::[GET /api/v1/status/events] FAILED (missing operationId: getEvents)
-------------------------------------------------

Extra operationIds in facility spec not found in official spec:
-------------------------------------------------
spec_compliance::[DELETE /api/v1/compute/cancel/{resource_id}/{job_id}] WARNING (extra operationId: cancelJob)
spec_compliance::[GET /api/v1/filesystem/checksum/{resource_id}] WARNING (extra operationId: checksum)
```

---

### Explicit Schema URL

```bash
python api-validator.py \
  --baseurl https://iri.example.org \
  --schema-url https://schemas.iri..example.org/openapi.json
```

---

### Local Schema File

```bash
python api-validator.py --schema-path ./openapi.json
```

Useful when validating an API against a local or in-progress schema.

---

### Custom Report Name

```bash
python api-validator.py --report-name custom-report-name
```

The report will produce two files:

* **self-contained HTML file** with ending `.html`.
* **XML file** with ending `.html`.

---

## What Is Being Checked

For each OpenAPI operation, Schemathesis automatically:

- Generates valid inputs based on Spec
- Generates invalid requests and methods not defined in Spec
- Sends HTTP requests
- Verifies response status codes and structure

---

## Header Sanitization (Remove non ansi characters)

Before each request, generated headers are sanitized to ensure:

- Header names are RFC-compliant tokens
- Header values are printable and safe

This keeps failures focused on **API behavior**, not HTTP encoding issues.

## IRI Endpoints Validation Matrix

Scripts like site-validation.py and build-report.py are used in a Github Workflow.

GitHub workflows validate one or more (as defined in the workflow list of sites) IRI Facility API deployments against:

- Their own OpenAPI schema
- The official IRI OpenAPI specification
- Spec compliance (which endpoints from the official spec are present or missing in Sites OpenAPI Specification)

For comparison, it also build Py implementation container, and test full test suite against the Fake Py Driver.

It produces per-site validation artifacts that are then used by build-report.py to produce a matrix chart.

### API versions and spec discovery

The workflow (`.github/workflows/matrix-generation.yaml`) runs every site against every API version (`v1`, `v2`). The `version` and `site` inputs narrow a manual run. It also runs on a schedule every Monday, Wednesday and Friday at 08:00 Pacific, for every site and version at the `quick` level with the default `10/s` rate limit. GitHub cron is UTC only, so the workflow has entries for 15:00 and 16:00 UTC, and its `schedule-gate` job runs only the one that is 08:00 Pacific that day (PDT or PST). The official spec for a version is `specification-<version>/openapi/all_spec_<version>.yaml`.

Sites publish their spec at different paths, so `site-validation.py --api-version <version>` tries, in order:

1. any `--spec-path` given on the command line;
2. `<site>/api/<version>/openapi.json`;
3. `<site>/openapi.json`.

A document is used only if it defines operations under `/api/<version>/`, so a v1 spec at `/openapi.json` is never tested as v2. If no candidate qualifies, the site is recorded as not supporting that version and no tests run for it. The reason (HTTP status, wrong version) is kept in `site.json` and in the report.

Run one site by hand:

```bash
python site-validation.py --api-version v2 --name NERSC \
  --official-schema ../specification-v2/openapi/all_spec_v2.yaml \
  --sites https://api.iri.nersc.gov/ --output-dir output/v2
python build-report.py --official-schema ../specification-v2/openapi/all_spec_v2.yaml --output-dir output/v2
```

In the official-spec run, `site-validation.py` passes the discovered spec as `--facility-schema-url`, and operations the site does not define (matched by operationId or by method and path) are skipped with `not in facility spec: <METHOD path>`. Without this, they would be called, get the 404 that the official spec documents, and show as PASSED. The report lists them as NOT_IMPLEMENTED.

`--rate-limit <count>/<s|m|h|d>` (on both scripts) caps the schemathesis request rate; schemathesis waits for a free slot instead of failing. The workflow's `rate_limit` input (default `10/s`) applies to every remote site per job, and a site's own `rate_limit` in the matrix wins: ALCF keeps `5/s` because it answers 429 above 10 requests/s per user and its v1 and v2 jobs run in parallel. The local reference implementation is not limited.

`site-validation.py --test-level` (workflow input `test_level`) sets how many cases schemathesis sends. Request counts are for one run of the 48-operation v2 spec against the reference implementation:

| Level | `api-validator.py` options | Requests |
|---|---|---|
| `quick` (default) | `--phases examples,fuzzing --max-examples 5` | about 290 |
| `standard` | `--phases examples,coverage,fuzzing --generation-mode positive --max-examples 5` | about 890 |
| `full` | `--phases examples,coverage,fuzzing --max-examples 20` | about 3100 |

The coverage phase sends boundary and invalid values for every parameter and is most of the difference. `quick` checks that each operation answers its examples and a few random valid and invalid requests as the spec says. Each site's `site.json` and `summary.json` entry records `test_level` and `rate_limit`, and the Markdown report names the level.

For the local reference implementation, the workflow builds `doe-iri/iri-facility-api-python` from branch `v1.2.0` for v1 and from `main` with the `examples/demo-adapter` submodule for v2.

### Result statuses

The matrix checks conformance with the OpenAPI spec. It does not tell whether a facility's service works for its users, and the report and the console say so. A failed schemathesis check alone is therefore not shown as FAIL: an operation that is in daily use but answers with a status code the spec does not document yet would look broken.

`api-validator.py --responses-json` records the HTTP status codes each operation answered with (`"error"` counts requests that got no response), and `site-validation.py` writes them to `<host>/{local,official}.responses.json`. A 501 Not Implemented answer is allowed by the spec, so it is still checked against the documented responses but is not reported as a server error. `build-report.py` then sets each test cell:

| Status | Meaning |
|---|---|
| `PASS` | Every check passed and no request was answered 501. |
| `PARTIAL` | The operation answers, but some requests got 501 (for example an unsupported filter), or checks failed while the operation answered below 500 at least once (an undocumented 429, a schema mismatch). |
| `NOT_IMPLEMENTED` | The operation is not in the facility's spec, or every request got 501. |
| `FAIL` | Checks failed and the operation never answered below 500: only server errors, timeouts or no response. |
| `SKIP` | In the facility's spec, but there is no test result. |
| `UNSUPPORTED` | The facility has no spec for this API version (N/A in the report). |

Results from runs before the response codes were recorded keep the plain schemathesis `PASS` or `FAIL`.

### Results layout

```text
test_results/
  index.json                    versions, latest summary and history entries
  <version>/latest/
    full-report.md              Markdown matrix
    summary.json                the same results as JSON
    <host>/site.json            name, base URL, discovered spec URL or the reason it is unsupported
    <host>/spec.compliance.json operations present, missing and extra
    <host>/{spec,local,official}.{html,xml}
    <host>/{local,official}.responses.json  HTTP status codes per operation
  <version>/history/<YYYY-MM-DD>/  copy of latest for each run
```

`summary.json` (`schema_version: 1`) lists the official operations and, per site, `supported`, `reason`, `spec_url`, `tested_at`, status counts in `totals`, links to the HTML reports, and an `operations` map from `"METHOD /path"` to `compliance`, `official` and `local` statuses. `official_responses` and `local_responses` hold the status code counts when they were recorded. `FAIL`, `PARTIAL` and `NOT_IMPLEMENTED` cells carry `official_detail` or `local_detail`: the schemathesis failure text with the response excerpt and the curl command to reproduce it (schemathesis filters the `Authorization` header), or a line such as "Answered 501 Not Implemented to 3 of 12 requests." Status values are `PASS`, `PARTIAL`, `NOT_IMPLEMENTED`, `FAIL`, `SKIP`, `EXTRA`, `EXTRA-PASS`, `EXTRA-FAIL` and `UNSUPPORTED`. Summaries written before 2026-12-18 also use `MISSING` (now `NOT_IMPLEMENTED`).

Paths in `index.json` and in a summary's `reports` are relative to `test_results/` and to the summary's directory, so a client can fetch `index.json` first and follow them.
