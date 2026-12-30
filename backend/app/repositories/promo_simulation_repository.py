from typing import Any

from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.promo_simulation import PromoSimulation


class PromoSimulationRepository:
    """Tenant-scoped persistence for PromoSimulation snapshots."""

    def __init__(self, db: Session) -> None:
        self._db = db

    def create(
        self,
        *,
        business_id: str,
        created_by: str,
        name: str | None,
        currency: str,
        calculation_version: str,
        input_payload: dict[str, Any],
        output_payload: dict[str, Any],
    ) -> PromoSimulation:
        record = PromoSimulation(
            business_id=business_id,
            created_by=created_by,
            name=name,
            currency=currency,
            calculation_version=calculation_version,
            input_payload=input_payload,
            output_payload=output_payload,
        )
        self._db.add(record)
        self._db.commit()
        self._db.refresh(record)
        return record

    def list_by_business(
        self,
        *,
        business_id: str,
        limit: int = 20,
        offset: int = 0,
    ) -> tuple[list[PromoSimulation], int]:
        total_stmt = (
            select(func.count())
            .select_from(PromoSimulation)
            .where(PromoSimulation.business_id == business_id)
        )
        total = int(self._db.execute(total_stmt).scalar_one())

        items_stmt = (
            select(PromoSimulation)
            .where(PromoSimulation.business_id == business_id)
            .order_by(PromoSimulation.created_at.desc())
            .limit(limit)
            .offset(offset)
        )
        items = list(self._db.execute(items_stmt).scalars().all())
        return items, total

    def get_by_id_for_business(
        self,
        *,
        simulation_id: str,
        business_id: str,
    ) -> PromoSimulation | None:
        stmt = select(PromoSimulation).where(
            PromoSimulation.id == simulation_id,
            PromoSimulation.business_id == business_id,
        )
        return self._db.execute(stmt).scalar_one_or_none()
