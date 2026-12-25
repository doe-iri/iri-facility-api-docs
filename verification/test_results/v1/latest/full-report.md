# API Endpoints Report (v1)

> This report checks each facility's API against the official OpenAPI specification with automated schemathesis requests. It shows spec conformance only. It does not show whether a facility's service works for its users: an operation marked PARTIAL can be in daily production use.

**Generated at:** 2026-12-25 21:15 UTC

**Official spec:** `specification-v1/openapi/all_spec_v1.yaml`

**Sites tested:** localhost, ALCF, ESnet_East, ESnet_West, NRP, SLAC

**Sites without a v1 spec:** NERSC, OLCF_Moderate, OLCF_Open

**Official endpoints defined in spec:** 45

**Schemathesis test level:** quick


**Status meanings:**

- PASS: every check passed.
- PARTIAL: the operation answers, but some requests got 501 Not Implemented or responses that do not match the spec (for example an undocumented status code).
- NOT IMPLEMENTED: the operation is not in the facility's spec, or every request got 501 Not Implemented.
- FAIL: the operation never gave a non-5xx answer (server errors, timeouts or no response).
- SKIP: in the facility's spec but not tested. N/A: the facility has no spec for this API version.

## Spec Compliance (OperationId and API available at site from official spec)

| operationId | localhost | ALCF | ESnet_East | ESnet_West | NERSC | NRP | OLCF_Moderate | OLCF_Open | SLAC |
|---|---|---|---|---|---|---|---|---|---|
| GET /api/v1/facility | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites/{site_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events/{event_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents/{incident_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/capabilities | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/capabilities/{capability_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id}/project_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations/{user_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| DELETE /api/v1/compute/cancel/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/compute/job/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| PUT /api/v1/compute/job/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/compute/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-not-implemented] |
| POST /api/v1/compute/status/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/compute/status/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/checksum/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| PUT /api/v1/filesystem/chmod/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| PUT /api/v1/filesystem/chown/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/compress/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/cp/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/download/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/extract/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/file/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/head/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/ls/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/mkdir/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/mv/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-not-implemented] |
| DELETE /api/v1/filesystem/rm/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/stat/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/symlink/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/tail/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/upload/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/view/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/task | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| DELETE /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |

## Official Spec Schemathesis Test

| operationId | localhost | ALCF | ESnet_East | ESnet_West | NERSC | NRP | OLCF_Moderate | OLCF_Open | SLAC |
|---|---|---|---|---|---|---|---|---|---|
| GET /api/v1/facility | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites/{site_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events/{event_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents/{incident_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/capabilities | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/capabilities/{capability_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id}/project_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations/{user_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| DELETE /api/v1/compute/cancel/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/compute/job/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| PUT /api/v1/compute/job/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/compute/resources | ![][badge-pass] | ![][badge-not-implemented] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-not-implemented] |
| POST /api/v1/compute/status/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/compute/status/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/checksum/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| PUT /api/v1/filesystem/chmod/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| PUT /api/v1/filesystem/chown/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/compress/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/cp/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/download/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/extract/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/file/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/head/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/ls/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/mkdir/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/mv/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/resources | ![][badge-pass] | ![][badge-not-implemented] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-not-implemented] |
| DELETE /api/v1/filesystem/rm/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/stat/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/symlink/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/tail/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/upload/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/view/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/task | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| DELETE /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |

## Local Site Schemathesis Test


**Total endpoints discovered across local schemas:** 45

| operationId | localhost | ALCF | ESnet_East | ESnet_West | NERSC | NRP | OLCF_Moderate | OLCF_Open | SLAC |
|---|---|---|---|---|---|---|---|---|---|
| GET /api/v1/facility | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites/{site_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events/{event_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents/{incident_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/capabilities | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/capabilities/{capability_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id}/project_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations/{user_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| DELETE /api/v1/compute/cancel/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/compute/job/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| PUT /api/v1/compute/job/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/compute/resources | ![][badge-pass] | ![][badge-not-implemented] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-not-implemented] |
| POST /api/v1/compute/status/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/compute/status/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/checksum/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| PUT /api/v1/filesystem/chmod/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| PUT /api/v1/filesystem/chown/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/compress/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/cp/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/download/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/extract/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/file/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/head/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/ls/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/mkdir/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/mv/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/resources | ![][badge-pass] | ![][badge-not-implemented] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-not-implemented] |
| DELETE /api/v1/filesystem/rm/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/stat/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/symlink/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/tail/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| POST /api/v1/filesystem/upload/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/filesystem/view/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/task | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| GET /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |
| DELETE /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-partial] |

## Sites without a v1 spec

- **NERSC** (https://api.iri.nersc.gov/): no v1 OpenAPI spec found (https://api.iri.nersc.gov/api/v1/openapi.json: unreachable: timed out; https://api.iri.nersc.gov/openapi.json: unreachable: timed out)
- **OLCF_Moderate** (https://amsc-moderate.s3m.olcf.ornl.gov/): no v1 OpenAPI spec found (https://amsc-moderate.s3m.olcf.ornl.gov/api/v1/openapi.json: HTTP 401; https://amsc-moderate.s3m.olcf.ornl.gov/openapi.json: HTTP 401)
- **OLCF_Open** (https://amsc-open.s3m.olcf.ornl.gov/): no v1 OpenAPI spec found (https://amsc-open.s3m.olcf.ornl.gov/api/v1/openapi.json: HTTP 401; https://amsc-open.s3m.olcf.ornl.gov/openapi.json: HTTP 401)

---

<!-- Badge references -->
[badge-pass]: https://img.shields.io/badge/PASS-brightgreen
[badge-fail]: https://img.shields.io/badge/FAIL-red
[badge-skip]: https://img.shields.io/badge/SKIP-lightgrey
[badge-partial]: https://img.shields.io/badge/PARTIAL-yellow
[badge-not-implemented]: https://img.shields.io/badge/NOT%20IMPLEMENTED-lightgrey
[badge-extra]: https://img.shields.io/badge/EXTRA-orange
[badge-extra-pass]: https://img.shields.io/badge/EXTRA--PASS-blue
[badge-extra-fail]: https://img.shields.io/badge/EXTRA--FAIL-purple
[badge-unsupported]: https://img.shields.io/badge/N%2FA-lightgrey