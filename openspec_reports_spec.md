# Reports Spec

## Overview
The Reports API exposes a paginated list endpoint over a deterministic in-memory dataset.

## Requirements

### R1: Health Endpoint
The system SHALL expose `GET /health` and return HTTP 200 with:

```json
{"status":"ok"}
```

### R2: Reports List Endpoint
The system SHALL expose `GET /reports` and return a JSON object with:
- `total` (integer, total matched records)
- `offset` (integer)
- `limit` (integer)
- `items` (array of report objects)

### R3: Report Public Shape
Each report in `items` SHALL contain:
- `id` (int)
- `title` (string)
- `status` (`pending|approved|rejected|archived`)
- `owner` (string)
- `amount` (number)
- `created_at` (ISO datetime)

Internal-only fields SHALL NOT appear in API responses.

### R4: Deterministic Dataset
The service SHALL initialize an in-memory dataset with exactly 120 rows.
Given the same code version and request, results SHALL be deterministic.

### R5: Filtering
`GET /reports` SHALL support optional filters:
- `status`
- `date_from` (inclusive lower bound on `created_at`)
- `date_to` (inclusive upper bound on `created_at`)

### R6: Sorting
`GET /reports` SHALL support sorting by:
- `id`
- `title`
- `status`
- `owner`
- `amount`
- `created_at`

Defaults:
- `sort=created_at`
- `descending=true`

### R7: Pagination
`GET /reports` SHALL support:
- `offset` (default `0`, minimum `0`)
- `limit` (default `20`, minimum `1`, maximum `200`)

The endpoint SHALL return only the page slice addressed by `offset` and `limit`.

### R8: Validation
Invalid enum values or out-of-range pagination inputs SHALL produce HTTP 422 validation errors.

