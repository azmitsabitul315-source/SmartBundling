from dataclasses import dataclass
from decimal import Decimal

CALCULATION_VERSION = "v1.0.0"

SIMULATION_DISCLAIMER = (
    "ROI dan laba promo merupakan simulasi berdasarkan volume dasar dan asumsi uplift "
    "yang Anda masukkan. Hasil bukan jaminan kenaikan penjualan atau laba aktual."
)

MARGIN_DEFINITION_NOTE = (
    "Margin yang ditampilkan adalah margin kontribusi setelah HPP dan biaya admin, "
    "bukan laba bersih akuntansi (belum termasuk pajak, ongkir, kemasan, atau overhead)."
)


class PromoCalculationError(ValueError):
    """Raised when domain validation fails for promo calculation inputs."""


@dataclass(frozen=True)
class PromoItemInput:
    """Single SKU/item included in a normal or bundle promo scenario."""

    item_name: str
    quantity: Decimal
    normal_unit_price: Decimal
    hpp_unit: Decimal


@dataclass(frozen=True)
class PromoCalculationInput:
    """Validated inputs for deterministic Margin & ROI Promo Calculator."""

    currency: str
    admin_fee_rate: Decimal
    promo_bundle_price: Decimal
    baseline_quantity: Decimal
    assumed_uplift_rate: Decimal
    items: tuple[PromoItemInput, ...]


@dataclass(frozen=True)
class PromoCalculationResult:
    """Deterministic calculation breakdown using Decimal precision."""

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
    roi_status: str
    q0: Decimal
    u: Decimal
    currency: str
    calculation_version: str
    disclaimer: str
    notes: tuple[str, ...]


def calculate_promo_metrics(
    payload: PromoCalculationInput,
    *,
    max_uplift_rate: Decimal = Decimal("10.0"),
) -> PromoCalculationResult:
    """Compute deterministic contribution margin and promo ROI.

    Follows 06_CALCULATOR_SPEC.md exactly using Decimal arithmetic.
    """
    currency = payload.currency.strip().upper()
    if not currency:
        raise PromoCalculationError("Mata uang (currency) wajib diisi.")

    if not payload.items:
        raise PromoCalculationError("Minimal harus ada satu item dalam simulasi.")

    if payload.admin_fee_rate < Decimal("0") or payload.admin_fee_rate > Decimal("1"):
        raise PromoCalculationError("Persentase biaya admin harus berada di antara 0 dan 1.")

    if payload.promo_bundle_price <= Decimal("0"):
        raise PromoCalculationError("Harga promo/bundling (Pb) harus lebih besar dari 0.")

    if payload.baseline_quantity < Decimal("0"):
        raise PromoCalculationError("Volume dasar (Q0) tidak boleh negatif.")

    if payload.assumed_uplift_rate < Decimal("0"):
        raise PromoCalculationError("Asumsi uplift (u) tidak boleh negatif.")

    if payload.assumed_uplift_rate > max_uplift_rate:
        raise PromoCalculationError(
            f"Asumsi uplift (u) melebihi batas maksimum terkonfigurasi ({max_uplift_rate})."
        )

    p0 = Decimal("0")
    hpp_total = Decimal("0")

    for item in payload.items:
        if not item.item_name.strip():
            raise PromoCalculationError("Nama item/SKU tidak boleh kosong.")
        if item.quantity <= Decimal("0"):
            raise PromoCalculationError(
                f"Kuantitas item '{item.item_name}' harus lebih besar dari 0."
            )
        if item.normal_unit_price < Decimal("0"):
            raise PromoCalculationError(
                f"Harga normal item '{item.item_name}' tidak boleh negatif."
            )
        if item.hpp_unit < Decimal("0"):
            raise PromoCalculationError(f"HPP item '{item.item_name}' tidak boleh negatif.")

        p0 += item.quantity * item.normal_unit_price
        hpp_total += item.quantity * item.hpp_unit

    if p0 <= Decimal("0"):
        raise PromoCalculationError("Total harga normal (P0) harus lebih besar dari 0.")

    pb = payload.promo_bundle_price
    a = payload.admin_fee_rate
    q0 = payload.baseline_quantity
    u = payload.assumed_uplift_rate

    admin_fee_amount = a * pb
    net_profit_per_bundle = pb - hpp_total - admin_fee_amount
    net_profit_margin_pct = (net_profit_per_bundle / pb) * Decimal("100")

    baseline_profit = q0 * (p0 - hpp_total - (a * p0))
    projected_volume = q0 * (Decimal("1") + u)
    projected_promo_profit = projected_volume * net_profit_per_bundle
    discount_cost = projected_volume * (p0 - pb)

    notes: list[str] = [MARGIN_DEFINITION_NOTE]

    if net_profit_per_bundle < Decimal("0"):
        notes.append(
            "Peringatan: Margin kontribusi promo bernilai negatif; "
            "harga promo tidak menutup HPP dan biaya admin."
        )

    if pb >= p0:
        promo_roi_pct: Decimal | None = None
        roi_status = "not_applicable"
        notes.append(
            "ROI promo tidak berlaku karena harga promo/bundling (Pb) >= harga normal (P0)."
        )
    elif discount_cost <= Decimal("0"):
        promo_roi_pct = None
        roi_status = "not_applicable"
        notes.append(
            "ROI promo tidak berlaku karena nilai diskon total bernilai nol "
            "(volume dasar Q0 = 0 atau tidak ada diskon)."
        )
    else:
        promo_roi_pct = ((projected_promo_profit - baseline_profit) / discount_cost) * Decimal(
            "100"
        )
        roi_status = "applicable"

    return PromoCalculationResult(
        p0=p0,
        pb=pb,
        hpp_total=hpp_total,
        admin_fee_amount=admin_fee_amount,
        net_profit_per_bundle=net_profit_per_bundle,
        net_profit_margin_pct=net_profit_margin_pct,
        baseline_profit=baseline_profit,
        projected_promo_profit=projected_promo_profit,
        discount_cost=discount_cost,
        promo_roi_pct=promo_roi_pct,
        roi_status=roi_status,
        q0=q0,
        u=u,
        currency=currency,
        calculation_version=CALCULATION_VERSION,
        disclaimer=SIMULATION_DISCLAIMER,
        notes=tuple(notes),
    )
