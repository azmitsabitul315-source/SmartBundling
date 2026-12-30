from datetime import date
from decimal import Decimal
from typing import Any

from sqlalchemy import Boolean, Date, ForeignKey, Index, Integer, Numeric, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.core.database import JSONType
from app.models.base import Base, TimestampMixin, new_uuid


class DeadStockRun(TimestampMixin, Base):
    """Snapshot header for a tenant-scoped Dead-Stock Radar inference run (Feature 4)."""

    __tablename__ = "dead_stock_runs"
    __table_args__ = (
        Index("ix_dead_stock_runs_business_created", "business_id", "created_at"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    business_id: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    cutoff_date: Mapped[date] = mapped_column(Date, nullable=False)
    horizon_days: Mapped[int] = mapped_column(Integer, nullable=False)
    model_version: Mapped[str | None] = mapped_column(String(64), nullable=True)
    dataset_reference: Mapped[str | None] = mapped_column(String(255), nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    interpretation: Mapped[str] = mapped_column(
        String(100),
        default="low_sales_risk_proxy_not_physical_dead_stock",
        nullable=False,
    )
    summary: Mapped[dict[str, Any]] = mapped_column(JSONType, nullable=False)
    created_by: Mapped[str] = mapped_column(String(64), nullable=False)

    predictions: Mapped[list["DeadStockPrediction"]] = relationship(
        back_populates="run",
        cascade="all, delete-orphan",
    )


class DeadStockPrediction(TimestampMixin, Base):
    """Per-SKU prediction snapshot for a Dead-Stock Radar run (Feature 4)."""

    __tablename__ = "dead_stock_predictions"
    __table_args__ = (
        Index("ix_dead_stock_predictions_run_business_sku", "run_id", "business_id", "sku"),
    )

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    run_id: Mapped[str] = mapped_column(
        String(36),
        ForeignKey("dead_stock_runs.id", ondelete="CASCADE"),
        index=True,
        nullable=False,
    )
    business_id: Mapped[str] = mapped_column(String(64), index=True, nullable=False)
    sku: Mapped[str] = mapped_column(String(100), index=True, nullable=False)
    description: Mapped[str | None] = mapped_column(String(255), nullable=True)
    status: Mapped[str] = mapped_column(String(32), nullable=False)
    risk_score: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    predicted_class: Mapped[int | None] = mapped_column(Integer, nullable=True)
    baseline_b1_flag: Mapped[bool | None] = mapped_column(Boolean, nullable=True)
    recency_days: Mapped[int | None] = mapped_column(Integer, nullable=True)
    qty_sum_30d: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    qty_sum_60d: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    qty_sum_90d: Mapped[int] = mapped_column(Integer, default=0, nullable=False)
    fast_moving_candidates: Mapped[list[str]] = mapped_column(
        JSONType, default=list, nullable=False
    )
    feature_snapshot: Mapped[dict[str, Any]] = mapped_column(JSONType, default=dict, nullable=False)

    run: Mapped[DeadStockRun] = relationship(back_populates="predictions")
