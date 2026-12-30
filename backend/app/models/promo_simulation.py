from typing import Any

from sqlalchemy import Index, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import JSONType
from app.models.base import Base, TimestampMixin, new_uuid


class PromoSimulation(TimestampMixin, Base):
    """Saved deterministic Margin & ROI Promo Calculator simulation (Feature 3)."""

    __tablename__ = "promo_simulations"
    __table_args__ = (
        Index("ix_promo_simulations_business_created", "business_id", "created_at"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    business_id: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    name: Mapped[str | None] = mapped_column(String(200), nullable=True)
    currency: Mapped[str] = mapped_column(String(10), nullable=False)
    calculation_version: Mapped[str] = mapped_column(String(32), nullable=False)
    input_payload: Mapped[dict[str, Any]] = mapped_column(JSONType, nullable=False)
    output_payload: Mapped[dict[str, Any]] = mapped_column(JSONType, nullable=False)
    created_by: Mapped[str] = mapped_column(String(64), nullable=False)
