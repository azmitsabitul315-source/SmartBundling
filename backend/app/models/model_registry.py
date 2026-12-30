from datetime import datetime
from typing import Any

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column

from app.core.database import JSONType
from app.models.base import Base, TimestampMixin, new_uuid


class MLModelRegistry(TimestampMixin, Base):
    """Registry of trained & validated Dead-Stock Radar model artifacts (Feature 4)."""

    __tablename__ = "ml_model_registry"

    id: Mapped[str] = mapped_column(String(36), primary_key=True, default=new_uuid)
    model_name: Mapped[str] = mapped_column(String(100), nullable=False)
    model_version: Mapped[str] = mapped_column(String(64), unique=True, index=True, nullable=False)
    algorithm: Mapped[str] = mapped_column(String(64), nullable=False)
    artifact_uri: Mapped[str] = mapped_column(String(500), nullable=False)
    feature_schema_version: Mapped[str] = mapped_column(String(32), nullable=False)
    dataset_reference: Mapped[str] = mapped_column(String(255), nullable=False)
    dataset_hash: Mapped[str | None] = mapped_column(String(128), nullable=True)
    cutoff_strategy: Mapped[str] = mapped_column(String(128), nullable=False)
    label_threshold_units: Mapped[int] = mapped_column(Integer, nullable=False)
    horizon_days: Mapped[int] = mapped_column(Integer, nullable=False)
    random_seed: Mapped[int] = mapped_column(Integer, nullable=False)
    metrics: Mapped[dict[str, Any]] = mapped_column(JSONType, nullable=False)
    status: Mapped[str] = mapped_column(String(32), index=True, nullable=False)
    trained_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
