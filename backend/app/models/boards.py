from __future__ import annotations

from datetime import datetime
from uuid import UUID, uuid4

from sqlmodel import Field

from app.models.tenancy import TenantScoped


class Board(TenantScoped, table=True):
    __tablename__ = "boards"

    id: UUID = Field(default_factory=uuid4, primary_key=True)
    name: str
    slug: str = Field(index=True)
    gateway_id: UUID | None = Field(default=None, foreign_key="gateways.id", index=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
