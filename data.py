from __future__ import annotations

from datetime import datetime, timedelta, timezone
from random import Random

from models import ReportRecord, ReportStatus

_DATA_SEED = 202605
_BASE_CREATED_AT = datetime(2026, 1, 1, 8, 0, tzinfo=timezone.utc)

_OWNERS = [
    "alice",
    "bob",
    "carol",
    "david",
    "erin",
    "fatima",
    "gokul",
    "harini",
]

_TOPICS = [
    "Revenue",
    "Compliance",
    "Inventory",
    "Operations",
    "Security",
    "Customer",
    "Vendors",
    "Quality",
]


def build_reports_dataset(size: int = 120) -> list[ReportRecord]:
    rng = Random(_DATA_SEED)
    statuses = list(ReportStatus)
    rows: list[ReportRecord] = []

    for idx in range(1, size + 1):
        owner = _OWNERS[(idx - 1) % len(_OWNERS)]
        topic = _TOPICS[rng.randrange(len(_TOPICS))]
        status = statuses[rng.randrange(len(statuses))]
        amount = round(150 + (rng.random() * 9850), 2)
        created_at = _BASE_CREATED_AT + timedelta(hours=(idx - 1) * 6)

        rows.append(
            ReportRecord(
                id=idx,
                title=f"{topic} Report {idx:03d}",
                status=status,
                owner=owner,
                amount=amount,
                created_at=created_at,
                internal_priority=rng.randint(1, 5),
            )
        )

    return rows


REPORTS: list[ReportRecord] = build_reports_dataset()

