"""Initial schema for Features 3 and 4

Revision ID: 0001_initial_fitur_3_4
Revises:
Create Date: 2026-12-31 00:45:00
"""

from collections.abc import Sequence

import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

from alembic import op

revision: str = "0001_initial_fitur_3_4"
down_revision: str | Sequence[str] | None = None
branch_labels: str | Sequence[str] | None = None
depends_on: str | Sequence[str] | None = None


def _json_type() -> sa.JSON:
    return sa.JSON().with_variant(postgresql.JSONB(astext_type=sa.Text()), "postgresql")


def upgrade() -> None:
    op.create_table(
        "promo_simulations",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("business_id", sa.String(length=64), nullable=False),
        sa.Column("name", sa.String(length=200), nullable=True),
        sa.Column("currency", sa.String(length=10), nullable=False),
        sa.Column("calculation_version", sa.String(length=32), nullable=False),
        sa.Column("input_payload", _json_type(), nullable=False),
        sa.Column("output_payload", _json_type(), nullable=False),
        sa.Column("created_by", sa.String(length=64), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_promo_simulations_business_id", "promo_simulations", ["business_id"])
    op.create_index(
        "ix_promo_simulations_business_created",
        "promo_simulations",
        ["business_id", "created_at"],
    )

    op.create_table(
        "ml_model_registry",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("model_name", sa.String(length=100), nullable=False),
        sa.Column("model_version", sa.String(length=64), nullable=False),
        sa.Column("algorithm", sa.String(length=64), nullable=False),
        sa.Column("artifact_uri", sa.String(length=500), nullable=False),
        sa.Column("feature_schema_version", sa.String(length=32), nullable=False),
        sa.Column("dataset_reference", sa.String(length=255), nullable=False),
        sa.Column("dataset_hash", sa.String(length=128), nullable=True),
        sa.Column("cutoff_strategy", sa.String(length=128), nullable=False),
        sa.Column("label_threshold_units", sa.Integer(), nullable=False),
        sa.Column("horizon_days", sa.Integer(), nullable=False),
        sa.Column("random_seed", sa.Integer(), nullable=False),
        sa.Column("metrics", _json_type(), nullable=False),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("trained_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index(
        "ix_ml_model_registry_model_version",
        "ml_model_registry",
        ["model_version"],
        unique=True,
    )
    op.create_index("ix_ml_model_registry_status", "ml_model_registry", ["status"])

    op.create_table(
        "dead_stock_runs",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("business_id", sa.String(length=64), nullable=False),
        sa.Column("cutoff_date", sa.Date(), nullable=False),
        sa.Column("horizon_days", sa.Integer(), nullable=False),
        sa.Column("model_version", sa.String(length=64), nullable=True),
        sa.Column("dataset_reference", sa.String(length=255), nullable=True),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("interpretation", sa.String(length=100), nullable=False),
        sa.Column("summary", _json_type(), nullable=False),
        sa.Column("created_by", sa.String(length=64), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_dead_stock_runs_business_id", "dead_stock_runs", ["business_id"])
    op.create_index(
        "ix_dead_stock_runs_business_created",
        "dead_stock_runs",
        ["business_id", "created_at"],
    )

    op.create_table(
        "dead_stock_predictions",
        sa.Column("id", sa.String(length=36), nullable=False),
        sa.Column("run_id", sa.String(length=36), nullable=False),
        sa.Column("business_id", sa.String(length=64), nullable=False),
        sa.Column("sku", sa.String(length=100), nullable=False),
        sa.Column("description", sa.String(length=255), nullable=True),
        sa.Column("status", sa.String(length=32), nullable=False),
        sa.Column("risk_score", sa.Numeric(precision=10, scale=6), nullable=True),
        sa.Column("predicted_class", sa.Integer(), nullable=True),
        sa.Column("baseline_b1_flag", sa.Boolean(), nullable=True),
        sa.Column("recency_days", sa.Integer(), nullable=True),
        sa.Column("qty_sum_30d", sa.Integer(), nullable=False),
        sa.Column("qty_sum_60d", sa.Integer(), nullable=False),
        sa.Column("qty_sum_90d", sa.Integer(), nullable=False),
        sa.Column("fast_moving_candidates", _json_type(), nullable=False),
        sa.Column("feature_snapshot", _json_type(), nullable=False),
        sa.Column("created_at", sa.DateTime(timezone=True), nullable=False),
        sa.Column("updated_at", sa.DateTime(timezone=True), nullable=False),
        sa.ForeignKeyConstraint(["run_id"], ["dead_stock_runs.id"], ondelete="CASCADE"),
        sa.PrimaryKeyConstraint("id"),
    )
    op.create_index("ix_dead_stock_predictions_run_id", "dead_stock_predictions", ["run_id"])
    op.create_index(
        "ix_dead_stock_predictions_business_id",
        "dead_stock_predictions",
        ["business_id"],
    )
    op.create_index("ix_dead_stock_predictions_sku", "dead_stock_predictions", ["sku"])
    op.create_index(
        "ix_dead_stock_predictions_run_business_sku",
        "dead_stock_predictions",
        ["run_id", "business_id", "sku"],
    )


def downgrade() -> None:
    op.drop_index("ix_dead_stock_predictions_run_business_sku", table_name="dead_stock_predictions")
    op.drop_index("ix_dead_stock_predictions_sku", table_name="dead_stock_predictions")
    op.drop_index("ix_dead_stock_predictions_business_id", table_name="dead_stock_predictions")
    op.drop_index("ix_dead_stock_predictions_run_id", table_name="dead_stock_predictions")
    op.drop_table("dead_stock_predictions")

    op.drop_index("ix_dead_stock_runs_business_created", table_name="dead_stock_runs")
    op.drop_index("ix_dead_stock_runs_business_id", table_name="dead_stock_runs")
    op.drop_table("dead_stock_runs")

    op.drop_index("ix_ml_model_registry_status", table_name="ml_model_registry")
    op.drop_index("ix_ml_model_registry_model_version", table_name="ml_model_registry")
    op.drop_table("ml_model_registry")

    op.drop_index("ix_promo_simulations_business_created", table_name="promo_simulations")
    op.drop_index("ix_promo_simulations_business_id", table_name="promo_simulations")
    op.drop_table("promo_simulations")
