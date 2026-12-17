# API Endpoints Report (v1)

**Generated at:** 2026-12-17 13:28 UTC

**Official spec:** `specification-v1/openapi/all_spec_v1.yaml`

**Sites tested:** localhost, ALCF, ESnet_East, ESnet_West, NERSC, NRP, SLAC

**Sites without a v1 spec:** OLCF_Moderate, OLCF_Open

**Official endpoints defined in spec:** 45

**Schemathesis test level:** standard


## Spec Compliance (OperationId and API available at site from official spec)

| operationId | localhost | ALCF | ESnet_East | ESnet_West | NERSC | NRP | OLCF_Moderate | OLCF_Open | SLAC |
|---|---|---|---|---|---|---|---|---|---|
| GET /api/v1/facility | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites/{site_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events/{event_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents/{incident_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/capabilities | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/capabilities/{capability_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id}/project_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations/{user_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| DELETE /api/v1/compute/cancel/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/compute/job/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| PUT /api/v1/compute/job/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/compute/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-missing] |
| POST /api/v1/compute/status/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/compute/status/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/checksum/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| PUT /api/v1/filesystem/chmod/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| PUT /api/v1/filesystem/chown/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/compress/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/cp/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/download/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/extract/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/file/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/head/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/ls/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/mkdir/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/mv/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-missing] |
| DELETE /api/v1/filesystem/rm/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/stat/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/symlink/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/tail/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| POST /api/v1/filesystem/upload/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/filesystem/view/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/task | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| DELETE /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |

## Official Spec Schemathesis Test

| operationId | localhost | ALCF | ESnet_East | ESnet_West | NERSC | NRP | OLCF_Moderate | OLCF_Open | SLAC |
|---|---|---|---|---|---|---|---|---|---|
| GET /api/v1/facility | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites/{site_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events/{event_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents/{incident_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/capabilities | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/capabilities/{capability_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id}/project_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations/{user_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| DELETE /api/v1/compute/cancel/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/compute/job/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| PUT /api/v1/compute/job/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/compute/resources | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-missing] |
| POST /api/v1/compute/status/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/compute/status/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/checksum/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| PUT /api/v1/filesystem/chmod/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| PUT /api/v1/filesystem/chown/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/compress/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/cp/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/download/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/extract/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/file/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/head/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/ls/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/mkdir/{resource_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/mv/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/resources | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-missing] |
| DELETE /api/v1/filesystem/rm/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/stat/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/symlink/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/tail/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/upload/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/view/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/task | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| DELETE /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |

## Local Site Schemathesis Test


**Total endpoints discovered across local schemas:** 45

| operationId | localhost | ALCF | ESnet_East | ESnet_West | NERSC | NRP | OLCF_Moderate | OLCF_Open | SLAC |
|---|---|---|---|---|---|---|---|---|---|
| GET /api/v1/facility | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/facility/sites/{site_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/events/{event_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/incidents/{incident_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/status/resources/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-pass] |
| GET /api/v1/account/capabilities | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/capabilities/{capability_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id}/project_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations/{user_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| DELETE /api/v1/compute/cancel/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/compute/job/{resource_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| PUT /api/v1/compute/job/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/compute/resources | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-missing] |
| POST /api/v1/compute/status/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/compute/status/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/checksum/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| PUT /api/v1/filesystem/chmod/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| PUT /api/v1/filesystem/chown/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/compress/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/cp/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/download/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/extract/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/file/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/head/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/ls/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/mkdir/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/mv/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/resources | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-missing] |
| DELETE /api/v1/filesystem/rm/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/stat/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/symlink/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/tail/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| POST /api/v1/filesystem/upload/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/filesystem/view/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/task | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| DELETE /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |
| GET /api/v1/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] | ![][badge-unsupported] | ![][badge-fail] |

## Sites without a v1 spec

- **OLCF_Moderate** (https://amsc-moderate.s3m.olcf.ornl.gov/): no v1 OpenAPI spec found (https://amsc-moderate.s3m.olcf.ornl.gov/api/v1/openapi.json: HTTP 401; https://amsc-moderate.s3m.olcf.ornl.gov/openapi.json: HTTP 401)
- **OLCF_Open** (https://amsc-open.s3m.olcf.ornl.gov/): no v1 OpenAPI spec found (https://amsc-open.s3m.olcf.ornl.gov/api/v1/openapi.json: HTTP 401; https://amsc-open.s3m.olcf.ornl.gov/openapi.json: HTTP 401)

---

<!-- Badge references -->
[badge-pass]: https://img.shields.io/badge/PASS-brightgreen
[badge-fail]: https://img.shields.io/badge/FAIL-red
[badge-skip]: https://img.shields.io/badge/SKIP-lightgrey
[badge-missing]: https://img.shields.io/badge/MISSING-red
[badge-extra]: https://img.shields.io/badge/EXTRA-orange
[badge-extra-pass]: https://img.shields.io/badge/EXTRA--PASS-blue
[badge-extra-fail]: https://img.shields.io/badge/EXTRA--FAIL-purple
[badge-unsupported]: https://img.shields.io/badge/N%2FA-lightgrey