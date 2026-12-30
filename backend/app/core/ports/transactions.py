from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal
from typing import Protocol


@dataclass(frozen=True)
class TransactionRecord:
    """Normalized transaction line item shared across analytics modules."""

    business_id: str
    invoice_no: str
    stock_code: str
    description: str | None
    quantity: int
    invoice_date: datetime
    unit_price: Decimal
    customer_id: str | None = None
    country: str | None = None


class TransactionRepositoryPort(Protocol):
    """Port for reading tenant-scoped transactions without duplicating core tables.

    When the team's shared `transactions` module is merged, implement this
    protocol with a SQLAlchemy adapter querying the shared table.
    """

    def get_transactions_for_business(
        self,
        business_id: str,
        before_date: datetime | None = None,
    ) -> list[TransactionRecord]: ...


class InMemoryTransactionRepository:
    """In-memory adapter used in unit/integration tests."""

    def __init__(self, records: list[TransactionRecord] | None = None) -> None:
        self._records: list[TransactionRecord] = list(records or [])

    def get_transactions_for_business(
        self,
        business_id: str,
        before_date: datetime | None = None,
    ) -> list[TransactionRecord]:
        results = [r for r in self._records if r.business_id == business_id]
        if before_date is not None:
            results = [r for r in results if r.invoice_date < before_date]
        return results
