from __future__ import annotations

from datetime import datetime

from fastapi import FastAPI, Query

from models import ReportsPage, ReportSortField, ReportStatus
from reports import query_reports

app = FastAPI(title="Reports API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/reports", response_model=ReportsPage)
def get_reports(
    status: ReportStatus | None = Query(default=None),
    date_from: datetime | None = Query(default=None),
    date_to: datetime | None = Query(default=None),
    sort: ReportSortField = Query(default=ReportSortField.created_at),
    descending: bool = Query(default=True),
    offset: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=200),
) -> ReportsPage:
    return query_reports(
        status=status,
        date_from=date_from,
        date_to=date_to,
        sort=sort,
        descending=descending,
        offset=offset,
        limit=limit,
    )

