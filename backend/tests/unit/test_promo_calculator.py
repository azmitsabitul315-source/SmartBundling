from decimal import Decimal

import pytest

from app.domain.pricing.calculator import (
    CALCULATION_VERSION,
    SIMULATION_DISCLAIMER,
    PromoCalculationError,
    PromoCalculationInput,
    PromoItemInput,
    calculate_promo_metrics,
)


def test_acceptance_fixture_manual_from_spec() -> None:
    """Fixture from 08_ACCEPTANCE_TESTS.md."""
    payload = PromoCalculationInput(
        currency="IDR",
        admin_fee_rate=Decimal("0.08"),
        promo_bundle_price=Decimal("42000"),
        baseline_quantity=Decimal("100"),
        assumed_uplift_rate=Decimal("0.20"),
        items=(
            PromoItemInput(
                item_name="Item A",
                quantity=Decimal("1"),
                normal_unit_price=Decimal("25000"),
                hpp_unit=Decimal("12000"),
            ),
            PromoItemInput(
                item_name="Item B",
                quantity=Decimal("1"),
                normal_unit_price=Decimal("22000"),
                hpp_unit=Decimal("10000"),
            ),
        ),
    )

    res = calculate_promo_metrics(payload)

    assert isinstance(res.p0, Decimal)
    assert res.p0 == Decimal("47000")
    assert res.hpp_total == Decimal("22000")
    assert res.admin_fee_amount == Decimal("3360.00")
    assert res.net_profit_per_bundle == Decimal("16640.00")
    assert abs(res.net_profit_margin_pct - Decimal("39.6190476")) < Decimal("0.000001")
    assert res.baseline_profit == Decimal("2124000.00")
    assert res.projected_promo_profit == Decimal("1996800.0000")
    assert res.discount_cost == Decimal("600000.00")
    assert res.roi_status == "applicable"
    assert res.promo_roi_pct is not None
    assert abs(res.promo_roi_pct - Decimal("-21.2")) < Decimal("0.000001")
    assert res.calculation_version == CALCULATION_VERSION
    assert res.disclaimer == SIMULATION_DISCLAIMER


def test_proposal_fixture_positive_roi() -> None:
    """Fixture from Proposal DATA MINING.docx p.14."""
    payload = PromoCalculationInput(
        currency="IDR",
        admin_fee_rate=Decimal("0.08"),
        promo_bundle_price=Decimal("45000"),
        baseline_quantity=Decimal("100"),
        assumed_uplift_rate=Decimal("0.30"),
        items=(
            PromoItemInput(
                item_name="Paket Contoh",
                quantity=Decimal("1"),
                normal_unit_price=Decimal("50000"),
                hpp_unit=Decimal("25000"),
            ),
        ),
    )

    res = calculate_promo_metrics(payload)

    assert res.p0 == Decimal("50000")
    assert res.hpp_total == Decimal("25000")
    assert abs(res.net_profit_margin_pct - Decimal("36.4444444")) < Decimal("0.0001")
    assert res.baseline_profit == Decimal("2100000.00")
    assert res.projected_promo_profit == Decimal("2132000.0000")
    assert res.discount_cost == Decimal("650000.00")
    assert res.roi_status == "applicable"
    assert res.promo_roi_pct is not None
    assert abs(res.promo_roi_pct - Decimal("4.9230769")) < Decimal("0.0001")


def test_single_item_and_multi_quantity_multiplication() -> None:
    payload = PromoCalculationInput(
        currency="idr",
        admin_fee_rate=Decimal("0.10"),
        promo_bundle_price=Decimal("50000"),
        baseline_quantity=Decimal("10"),
        assumed_uplift_rate=Decimal("0.10"),
        items=(
            PromoItemInput(
                item_name="Kopi",
                quantity=Decimal("2"),
                normal_unit_price=Decimal("20000"),
                hpp_unit=Decimal("8000"),
            ),
            PromoItemInput(
                item_name="Snack",
                quantity=Decimal("3"),
                normal_unit_price=Decimal("10000"),
                hpp_unit=Decimal("4000"),
            ),
        ),
    )

    res = calculate_promo_metrics(payload)
    assert res.currency == "IDR"
    assert res.p0 == Decimal("70000")
    assert res.hpp_total == Decimal("28000")


@pytest.mark.parametrize("pb_value", ["47000", "50000"])
def test_pb_gte_p0_makes_roi_not_applicable(pb_value: str) -> None:
    payload = PromoCalculationInput(
        currency="IDR",
        admin_fee_rate=Decimal("0.08"),
        promo_bundle_price=Decimal(pb_value),
        baseline_quantity=Decimal("100"),
        assumed_uplift_rate=Decimal("0.20"),
        items=(
            PromoItemInput(
                item_name="Item A",
                quantity=Decimal("1"),
                normal_unit_price=Decimal("47000"),
                hpp_unit=Decimal("20000"),
            ),
        ),
    )

    res = calculate_promo_metrics(payload)
    assert res.promo_roi_pct is None
    assert res.roi_status == "not_applicable"
    assert any("Pb" in note for note in res.notes)


def test_zero_baseline_quantity_avoids_division_by_zero() -> None:
    payload = PromoCalculationInput(
        currency="IDR",
        admin_fee_rate=Decimal("0.08"),
        promo_bundle_price=Decimal("40000"),
        baseline_quantity=Decimal("0"),
        assumed_uplift_rate=Decimal("0.20"),
        items=(
            PromoItemInput(
                item_name="Item A",
                quantity=Decimal("1"),
                normal_unit_price=Decimal("50000"),
                hpp_unit=Decimal("20000"),
            ),
        ),
    )

    res = calculate_promo_metrics(payload)
    assert res.baseline_profit == Decimal("0")
    assert res.discount_cost == Decimal("0")
    assert res.promo_roi_pct is None
    assert res.roi_status == "not_applicable"


def test_negative_margin_is_still_displayed_with_warning() -> None:
    payload = PromoCalculationInput(
        currency="IDR",
        admin_fee_rate=Decimal("0.10"),
        promo_bundle_price=Decimal("10000"),
        baseline_quantity=Decimal("10"),
        assumed_uplift_rate=Decimal("0.20"),
        items=(
            PromoItemInput(
                item_name="Item Rugi",
                quantity=Decimal("1"),
                normal_unit_price=Decimal("15000"),
                hpp_unit=Decimal("12000"),
            ),
        ),
    )

    res = calculate_promo_metrics(payload)
    assert res.net_profit_per_bundle < Decimal("0")
    assert res.net_profit_margin_pct < Decimal("0")
    assert any("negatif" in note.lower() for note in res.notes)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"promo_bundle_price": Decimal("0")},
        {"promo_bundle_price": Decimal("-1000")},
        {"admin_fee_rate": Decimal("-0.01")},
        {"admin_fee_rate": Decimal("1.01")},
        {"baseline_quantity": Decimal("-1")},
        {"assumed_uplift_rate": Decimal("-0.1")},
        {"assumed_uplift_rate": Decimal("11.0")},
        {"currency": "   "},
        {"items": ()},
    ],
)
def test_invalid_inputs_rejected(kwargs: dict) -> None:
    base = {
        "currency": "IDR",
        "admin_fee_rate": Decimal("0.08"),
        "promo_bundle_price": Decimal("40000"),
        "baseline_quantity": Decimal("10"),
        "assumed_uplift_rate": Decimal("0.20"),
        "items": (
            PromoItemInput(
                item_name="Item A",
                quantity=Decimal("1"),
                normal_unit_price=Decimal("50000"),
                hpp_unit=Decimal("20000"),
            ),
        ),
    }
    base.update(kwargs)
    with pytest.raises(PromoCalculationError):
        calculate_promo_metrics(PromoCalculationInput(**base))
