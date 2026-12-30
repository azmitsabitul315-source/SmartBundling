from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class PromoItemSchema(BaseModel):
    """Single item in a promo/bundle calculation request."""

    model_config = ConfigDict(str_strip_whitespace=True)

    item_name: str = Field(..., min_length=1, max_length=200)
    quantity: Decimal = Field(..., gt=0)
    normal_unit_price: Decimal = Field(..., ge=0)
    hpp_unit: Decimal = Field(..., ge=0)


class PromoPreviewRequest(BaseModel):
    """Request payload for POST /api/v1/promo-calculator/preview."""

    model_config = ConfigDict(str_strip_whitespace=True)

    currency: str = Field(..., min_length=1, max_length=10)
    admin_fee_rate: Decimal = Field(..., ge=0, le=1)
    promo_bundle_price: Decimal = Field(..., gt=0)
    baseline_quantity: Decimal = Field(..., ge=0)
    assumed_uplift_rate: Decimal = Field(..., ge=0)
    items: list[PromoItemSchema] = Field(..., min_length=1)


class PromoSimulationCreateRequest(PromoPreviewRequest):
    """Request payload for POST /api/v1/promo-calculator/simulations."""

    name: str | None = Field(default=None, max_length=200)


class PromoCalculationResponse(BaseModel):
    """Deterministic breakdown returned by preview & stored in simulation output_payload."""

    p0: Decimal
    pb: Decimal
    hpp_total: Decimal
    admin_fee_amount: Decimal
    net_profit_per_bundle: Decimal
    net_profit_margin_pct: Decimal
    baseline_profit: Decimal
    projected_promo_profit: Decimal
    discount_cost: Decimal
    promo_roi_pct: Decimal | None
    roi_status: Literal["applicable", "not_applicable"]
    q0: Decimal
    u: Decimal
    currency: str
    calculation_version: str
    disclaimer: str
    notes: list[str]


class PromoSimulationResponse(BaseModel):
    """Persisted simulation record scoped to active tenant."""

    id: str
    business_id: str
    name: str | None
    currency: str
    calculation_version: str
    input_payload: dict
    output_payload: PromoCalculationResponse
    created_by: str
    created_at: datetime
    updated_at: datetime


class PromoSimulationListResponse(BaseModel):
    """Paginated list of tenant-scoped promo simulations."""

    items: list[PromoSimulationResponse]
    total: int
    limit: int
    offset: int
