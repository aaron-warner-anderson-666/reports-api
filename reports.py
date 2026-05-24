from __future__ import annotations

from datetime import datetime, timezone

from data import REPORTS
from models import (
    ReportPublic,
    ReportRecord,
    ReportsPage,
    ReportSortField,
    ReportStatus,
)


def _to_utc(value: datetime | None) -> datetime | None:
    if value is None:
        return None
    if value.tzinfo is None:
        return value.replace(tzinfo=timezone.utc)
    return value.astimezone(timezone.utc)


def _filter_reports(
    rows: list[ReportRecord],
    *,
    status: ReportStatus | None,
    date_from: datetime | None,
    date_to: datetime | None,
) -> list[ReportRecord]:
    start = _to_utc(date_from)
    end = _to_utc(date_to)

    filtered: list[ReportRecord] = []
    for row in rows:
        created = _to_utc(row.created_at)

        if status is not None and row.status != status:
            continue
        if start is not None and created is not None and created < start:
            continue
        if end is not None and created is not None and created > end:
            continue

        filtered.append(row)

    return filtered


def _sort_key(sort_field: ReportSortField):
    if sort_field == ReportSortField.id:
        return lambda row: row.id
    if sort_field == ReportSortField.title:
        return lambda row: row.title.lower()
    if sort_field == ReportSortField.status:
        return lambda row: row.status.value
    if sort_field == ReportSortField.owner:
        return lambda row: row.owner.lower()
    if sort_field == ReportSortField.amount:
        return lambda row: row.amount
    return lambda row: row.created_at


def query_reports(
    *,
    status: ReportStatus | None,
    date_from: datetime | None,
    date_to: datetime | None,
    sort: ReportSortField,
    descending: bool,
    offset: int,
    limit: int,
) -> ReportsPage:
    filtered = _filter_reports(
        REPORTS,
        status=status,
        date_from=date_from,
        date_to=date_to,
    )

    filtered.sort(key=_sort_key(sort), reverse=descending)

    total = len(filtered)
    page = filtered[offset : offset + limit]
    items = [
        ReportPublic(
            id=row.id,
            title=row.title,
            status=row.status,
            owner=row.owner,
            amount=row.amount,
            created_at=row.created_at,
        )
        for row in page
    ]

    return ReportsPage(total=total, offset=offset, limit=limit, items=items)

