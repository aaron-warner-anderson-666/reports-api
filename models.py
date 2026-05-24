from __future__ import annotations

from datetime import datetime
from enum import Enum

from pydantic import BaseModel, ConfigDict, Field


class ReportStatus(str, Enum):
    pending = "pending"
    approved = "approved"
    rejected = "rejected"
    archived = "archived"


class ReportSortField(str, Enum):
    id = "id"
    title = "title"
    status = "status"
    owner = "owner"
    amount = "amount"
    created_at = "created_at"


class ReportRecord(BaseModel):
    model_config = ConfigDict(frozen=True)

    id: int = Field(ge=1)
    title: str
    status: ReportStatus
    owner: str
    amount: float = Field(ge=0)
    created_at: datetime
    internal_priority: int = Field(ge=1, le=5)


class ReportPublic(BaseModel):
    id: int
    title: str
    status: ReportStatus
    owner: str
    amount: float
    created_at: datetime


class ReportsPage(BaseModel):
    total: int = Field(ge=0)
    offset: int = Field(ge=0)
    limit: int = Field(ge=1)
    items: list[ReportPublic]

