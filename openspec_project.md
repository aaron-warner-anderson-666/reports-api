# Project Context

## Name
Reports API

## Purpose
Provide a lightweight HTTP service for listing report records with predictable filtering, sorting, and pagination behavior.

## Scope
- In-memory deterministic dataset for workshop use.
- Read-only endpoints:
  - `GET /health`
  - `GET /reports`
- Query-driven retrieval for report records.

## Out of Scope
- Persistent storage (SQL/NoSQL).
- Authentication and authorization.
- Report creation, update, or deletion endpoints.

## Domain Notes
- A report has business-facing fields (`id`, `title`, `status`, `owner`, `amount`, `created_at`).
- Internal fields can exist in internal models but must not leak to public API responses.

## API Quality Expectations
- Stable JSON shape across runs.
- Explicit parameter validation.
- Deterministic ordering given the same query.
- Clear defaults for optional query parameters.

## Tech Stack
- Python 3.10+
- FastAPI
- Pydantic

