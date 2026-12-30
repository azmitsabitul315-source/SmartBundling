from fastapi import APIRouter, Depends, Query, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.tenant import TenantContext, get_current_tenant
from app.schemas.promo_calculator import (
    PromoCalculationResponse,
    PromoPreviewRequest,
    PromoSimulationCreateRequest,
    PromoSimulationListResponse,
    PromoSimulationResponse,
)
from app.services.promo_calculator_service import PromoCalculatorService

router = APIRouter(prefix="/promo-calculator", tags=["Feature 3: Promo Calculator"])


@router.post("/preview", response_model=PromoCalculationResponse)
def preview_promo_calculation(
    payload: PromoPreviewRequest,
    _tenant: TenantContext = Depends(get_current_tenant),
    db: Session = Depends(get_db),
) -> PromoCalculationResponse:
    service = PromoCalculatorService(db)
    return service.preview(payload)


@router.post(
    "/simulations",
    response_model=PromoSimulationResponse,
    status_code=status.HTTP_201_CREATED,
)
def create_promo_simulation(
    payload: PromoSimulationCreateRequest,
    tenant: TenantContext = Depends(get_current_tenant),
    db: Session = Depends(get_db),
) -> PromoSimulationResponse:
    service = PromoCalculatorService(db)
    return service.create_simulation(tenant=tenant, payload=payload)


@router.get("/simulations", response_model=PromoSimulationListResponse)
def list_promo_simulations(
    limit: int = Query(default=20, ge=1, le=100),
    offset: int = Query(default=0, ge=0),
    tenant: TenantContext = Depends(get_current_tenant),
    db: Session = Depends(get_db),
) -> PromoSimulationListResponse:
    service = PromoCalculatorService(db)
    return service.list_simulations(tenant=tenant, limit=limit, offset=offset)


@router.get("/simulations/{simulation_id}", response_model=PromoSimulationResponse)
def get_promo_simulation(
    simulation_id: str,
    tenant: TenantContext = Depends(get_current_tenant),
    db: Session = Depends(get_db),
) -> PromoSimulationResponse:
    service = PromoCalculatorService(db)
    return service.get_simulation(tenant=tenant, simulation_id=simulation_id)
