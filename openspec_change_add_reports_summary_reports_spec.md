# Reports Spec Delta

## ADDS

### R9: Reports Summary Endpoint
The system SHALL expose `GET /reports/summary` and return HTTP 200 with:
- `total` (int): total number of reports in dataset
- `by_status` (object) with integer keys:
  - `pending`
  - `approved`
  - `rejected`
  - `archived`

### R10: Summary Consistency
For any response from `GET /reports/summary`, the sum of all `by_status` values SHALL equal `total`.

