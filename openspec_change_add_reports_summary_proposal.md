# Proposal: Add Reports Summary Endpoint

## Why
Clients often need quick aggregate counts by status without fetching a full paginated list from `GET /reports`.

## What Changes
- Add a new read-only endpoint: `GET /reports/summary`
- Return:
  - `total` reports
  - count per status (`pending`, `approved`, `rejected`, `archived`)
- Keep dataset source unchanged (same in-memory deterministic data).

## Impact
- Backward compatible: no changes to existing endpoints.
- Improves client efficiency for dashboard-like views.

