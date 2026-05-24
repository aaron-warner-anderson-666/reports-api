# Reports API

A small FastAPI service that exposes a paginated `/reports` endpoint backed by a deterministic in-memory dataset.

## Submission Note

This repository is provided as a flat-file layout because nested folder upload failed in browser upload mode.
Functionality is the same as the workshop requirement.

## Flat File Layout

```text
main.py
models.py
data.py
reports.py
test_api.py
openspec_project.md
openspec_reports_spec.md
openspec_change_add_reports_summary_proposal.md
openspec_change_add_reports_summary_tasks.md
openspec_change_add_reports_summary_reports_spec.md
pyproject.toml
README.md
.gitignore
```

## Requirements

- Python 3.10+
- pip

## Setup

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
# source .venv/bin/activate

pip install -e .
```

## Run the API

```bash
uvicorn main:app --reload --port 8000
```

## Quick Check

```bash
curl "http://localhost:8000/health"
curl "http://localhost:8000/reports?limit=3"
```

## Run Tests

```bash
pytest test_api.py
```

## Endpoints

- `GET /health`: Returns `{"status": "ok"}`.
- `GET /reports`: Paginated list of reports with filtering and sorting.

## `/reports` query parameters

- `status` (enum): One of `pending`, `approved`, `rejected`, `archived`.
- `date_from` (datetime ISO): Lower bound on `created_at` (inclusive).
- `date_to` (datetime ISO): Upper bound on `created_at` (inclusive).
- `sort` (string, default `created_at`): One of `id`, `title`, `status`, `owner`, `amount`, `created_at`.
- `descending` (bool, default `true`): Sort direction.
- `offset` (int >= 0, default `0`): Pagination offset.
- `limit` (int 1..200, default `20`): Page size.