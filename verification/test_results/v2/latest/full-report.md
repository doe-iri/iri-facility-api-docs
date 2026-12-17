# API Endpoints Report (v2)

**Generated at:** 2026-12-17 13:28 UTC

**Official spec:** `specification-v2/openapi/all_spec_v2.yaml`

**Sites tested:** localhost, ALCF, ESnet_East, ESnet_West, NERSC, NRP, OLCF_Moderate, OLCF_Open

**Sites without a v2 spec:** SLAC

**Official endpoints defined in spec:** 48

**Schemathesis test level:** standard


## Spec Compliance (OperationId and API available at site from official spec)

| operationId | localhost | ALCF | ESnet_East | ESnet_West | NERSC | NRP | OLCF_Moderate | OLCF_Open | SLAC |
|---|---|---|---|---|---|---|---|---|---|
| GET /api/v2/facility | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/facility/sites | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/facility/sites/{site_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/events | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/events/{event_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/incidents | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/incidents/{incident_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/resources/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/account/capabilities | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/capabilities/{capability_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations/{project_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations/{user_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/whoami | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| DELETE /api/v2/compute/cancel/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| POST /api/v2/compute/job/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| PUT /api/v2/compute/job/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/compute/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| POST /api/v2/compute/status/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/compute/status/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| POST /api/v2/filesystem/checksum/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/chmod/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/chown/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/compress/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/cp/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/download/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/extract/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/file/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/head/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/ls/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/mkdir/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/mv/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/rm/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/stat/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/symlink/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/tail/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/upload/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/view/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/storage/access-endpoints/{resource_id} | ![][badge-pass] | ![][badge-missing] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/storage/locations/{resource_id} | ![][badge-pass] | ![][badge-missing] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/task | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| DELETE /api/v2/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |

## Official Spec Schemathesis Test

| operationId | localhost | ALCF | ESnet_East | ESnet_West | NERSC | NRP | OLCF_Moderate | OLCF_Open | SLAC |
|---|---|---|---|---|---|---|---|---|---|
| GET /api/v2/facility | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/facility/sites | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/facility/sites/{site_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/events | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/events/{event_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/incidents | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/incidents/{incident_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/resources | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/resources/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/account/capabilities | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/capabilities/{capability_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations/{project_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations/{user_allocation_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/whoami | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| DELETE /api/v2/compute/cancel/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| POST /api/v2/compute/job/{resource_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| PUT /api/v2/compute/job/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/compute/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| POST /api/v2/compute/status/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/compute/status/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| POST /api/v2/filesystem/checksum/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/chmod/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/chown/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/compress/{resource_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/cp/{resource_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/download/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/extract/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/file/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/head/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/ls/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/mkdir/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/mv/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/rm/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/stat/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/symlink/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/tail/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/upload/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/view/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/storage/access-endpoints/{resource_id} | ![][badge-pass] | ![][badge-missing] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/storage/locations/{resource_id} | ![][badge-pass] | ![][badge-missing] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/task | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| DELETE /api/v2/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |

## Local Site Schemathesis Test


**Total endpoints discovered across local schemas:** 48

| operationId | localhost | ALCF | ESnet_East | ESnet_West | NERSC | NRP | OLCF_Moderate | OLCF_Open | SLAC |
|---|---|---|---|---|---|---|---|---|---|
| GET /api/v2/facility | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/facility/sites | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/facility/sites/{site_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/events | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/events/{event_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/incidents | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/incidents/{incident_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/resources | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/status/resources/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/account/capabilities | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/capabilities/{capability_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations/{project_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/projects/{project_id}/project_allocations/{project_allocation_id}/user_allocations/{user_allocation_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/account/whoami | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| DELETE /api/v2/compute/cancel/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| POST /api/v2/compute/job/{resource_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| PUT /api/v2/compute/job/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/compute/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| POST /api/v2/compute/status/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/compute/status/{resource_id}/{job_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| POST /api/v2/filesystem/checksum/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/chmod/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/chown/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/compress/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/cp/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/download/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/extract/{resource_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/file/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/head/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/ls/{resource_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/mkdir/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/mv/{resource_id} | ![][badge-pass] | ![][badge-fail] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/resources | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/rm/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/stat/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/symlink/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/tail/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/upload/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| POST /api/v2/filesystem/view/{resource_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/storage/access-endpoints/{resource_id} | ![][badge-pass] | ![][badge-missing] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/storage/locations/{resource_id} | ![][badge-pass] | ![][badge-missing] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-unsupported] |
| GET /api/v2/task | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| DELETE /api/v2/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |
| GET /api/v2/task/{task_id} | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-pass] | ![][badge-missing] | ![][badge-missing] | ![][badge-unsupported] |

## Sites without a v2 spec

- **SLAC** (https://iri.slac.stanford.edu/): no v2 OpenAPI spec found (https://iri.slac.stanford.edu/api/v2/openapi.json: HTTP 404; https://iri.slac.stanford.edu/openapi.json: no operations under /api/v2/)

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