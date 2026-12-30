from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.core.tenant import TenantContext
from app.domain.pricing.calculator import (
    PromoCalculationError,
    PromoCalculationInput,
    PromoCalculationResult,
    PromoItemInput,
    calculate_promo_metrics,
)
from app.repositories.promo_simulation_repository import PromoSimulationRepository
from app.schemas.promo_calculator import (
    PromoCalculationResponse,
    PromoPreviewRequest,
    PromoSimulationCreateRequest,
    PromoSimulationListResponse,
    PromoSimulationResponse,
)


def _to_domain_input(payload: PromoPreviewRequest) -> PromoCalculationInput:
    return PromoCalculationInput(
        currency=payload.currency,
        admin_fee_rate=payload.admin_fee_rate,
        promo_bundle_price=payload.promo_bundle_price,
        baseline_quantity=payload.baseline_quantity,
        assumed_uplift_rate=payload.assumed_uplift_rate,
        items=tuple(
            PromoItemInput(
                item_name=item.item_name,
                quantity=item.quantity,
                normal_unit_price=item.normal_unit_price,
                hpp_unit=item.hpp_unit,
            )
            for item in payload.items
        ),
    )


def _to_response(result: PromoCalculationResult) -> PromoCalculationResponse:
    return PromoCalculationResponse(
        p0=result.p0,
        pb=result.pb,
        hpp_total=result.hpp_total,
        admin_fee_amount=result.admin_fee_amount,
        net_profit_per_bundle=result.net_profit_per_bundle,
        net_profit_margin_pct=result.net_profit_margin_pct,
        baseline_profit=result.baseline_profit,
        projected_promo_profit=result.projected_promo_profit,
        discount_cost=result.discount_cost,
        promo_roi_pct=result.promo_roi_pct,
        roi_status=result.roi_status,  # type: ignore[arg-type]
        q0=result.q0,
        u=result.u,
        currency=result.currency,
        calculation_version=result.calculation_version,
        disclaimer=result.disclaimer,
        notes=list(result.notes),
    )


class PromoCalculatorService:
    """Application service orchestrating promo calculation & tenant-scoped history."""

    def __init__(self, db: Session) -> None:
        self._repo = PromoSimulationRepository(db)
        self._settings = get_settings()

    def preview(self, payload: PromoPreviewRequest) -> PromoCalculationResponse:
        try:
            result = calculate_promo_metrics(
                _to_domain_input(payload),
                max_uplift_rate=self._settings.max_uplift_rate,
            )
        except PromoCalculationError as exc:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=str(exc),
            ) from exc
        return _to_response(result)

    def create_simulation(
        self,
        *,
        tenant: TenantContext,
        payload: PromoSimulationCreateRequest,
    ) -> PromoSimulationResponse:
        output = self.preview(payload)
        record = self._repo.create(
            business_id=tenant.business_id,
            created_by=tenant.user_id,
            name=payload.name,
            currency=output.currency,
            calculation_version=output.calculation_version,
            input_payload=payload.model_dump(mode="json"),
            output_payload=output.model_dump(mode="json"),
        )
        return PromoSimulationResponse.model_validate(record, from_attributes=True)

    def list_simulations(
        self,
        *,
        tenant: TenantContext,
        limit: int = 20,
        offset: int = 0,
    ) -> PromoSimulationListResponse:
        items, total = self._repo.list_by_business(
            business_id=tenant.business_id,
            limit=limit,
            offset=offset,
        )
        return PromoSimulationListResponse(
            items=[
                PromoSimulationResponse.model_validate(item, from_attributes=True)
                for item in items
            ],
            total=total,
            limit=limit,
            offset=offset,
        )

    def get_simulation(
        self,
        *,
        tenant: TenantContext,
        simulation_id: str,
    ) -> PromoSimulationResponse:
        record = self._repo.get_by_id_for_business(
            simulation_id=simulation_id,
            business_id=tenant.business_id,
        )
        if record is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Simulation not found.",
            )
        return PromoSimulationResponse.model_validate(record, from_attributes=True)
