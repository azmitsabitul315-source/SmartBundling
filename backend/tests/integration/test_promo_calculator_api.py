from decimal import Decimal

from fastapi.testclient import TestClient

SAMPLE_PAYLOAD = {
    "currency": "IDR",
    "admin_fee_rate": 0.08,
    "promo_bundle_price": "42000",
    "baseline_quantity": "100",
    "assumed_uplift_rate": 0.20,
    "items": [
        {
            "item_name": "Kopi Susu",
            "quantity": "1",
            "normal_unit_price": "25000",
            "hpp_unit": "12000",
        },
        {
            "item_name": "Roti Coklat",
            "quantity": "1",
            "normal_unit_price": "22000",
            "hpp_unit": "10000",
        },
    ],
}


def test_health_endpoint(client: TestClient) -> None:
    res = client.get("/health")
    assert res.status_code == 200
    assert res.json()["status"] == "ok"


def test_missing_tenant_header_returns_401(client: TestClient) -> None:
    res = client.post("/api/v1/promo-calculator/preview", json=SAMPLE_PAYLOAD)
    assert res.status_code == 401


def test_preview_endpoint_returns_expected_breakdown(client: TestClient) -> None:
    res = client.post(
        "/api/v1/promo-calculator/preview",
        headers={"X-Business-Id": "biz-1"},
        json=SAMPLE_PAYLOAD,
    )
    assert res.status_code == 200
    data = res.json()
    assert Decimal(str(data["p0"])) == Decimal("47000")
    assert Decimal(str(data["hpp_total"])) == Decimal("22000")
    assert Decimal(str(data["admin_fee_amount"])) == Decimal("3360")
    assert Decimal(str(data["net_profit_per_bundle"])) == Decimal("16640")
    assert abs(Decimal(str(data["promo_roi_pct"])) - Decimal("-21.2")) < Decimal("0.0001")
    assert data["roi_status"] == "applicable"
    assert "simulasi" in data["disclaimer"].lower()


def test_create_list_and_tenant_isolation(client: TestClient) -> None:
    create_payload = {**SAMPLE_PAYLOAD, "name": "Promo Kopi Roti"}
    create_res = client.post(
        "/api/v1/promo-calculator/simulations",
        headers={"X-Business-Id": "tenant-a", "X-User-Id": "user-a"},
        json=create_payload,
    )
    assert create_res.status_code == 201
    created = create_res.json()
    sim_id = created["id"]
    assert created["business_id"] == "tenant-a"
    assert created["created_by"] == "user-a"
    assert created["name"] == "Promo Kopi Roti"

    # Tenant A can list and fetch detail
    list_a = client.get(
        "/api/v1/promo-calculator/simulations",
        headers={"X-Business-Id": "tenant-a"},
    )
    assert list_a.status_code == 200
    assert list_a.json()["total"] == 1
    assert list_a.json()["items"][0]["id"] == sim_id

    detail_a = client.get(
        f"/api/v1/promo-calculator/simulations/{sim_id}",
        headers={"X-Business-Id": "tenant-a"},
    )
    assert detail_a.status_code == 200

    # Tenant B cannot see Tenant A's simulations
    list_b = client.get(
        "/api/v1/promo-calculator/simulations",
        headers={"X-Business-Id": "tenant-b"},
    )
    assert list_b.status_code == 200
    assert list_b.json()["total"] == 0
    assert list_b.json()["items"] == []

    detail_b = client.get(
        f"/api/v1/promo-calculator/simulations/{sim_id}",
        headers={"X-Business-Id": "tenant-b"},
    )
    assert detail_b.status_code == 404


def test_invalid_payload_returns_422(client: TestClient) -> None:
    bad_payload = {**SAMPLE_PAYLOAD, "promo_bundle_price": "-100"}
    res = client.post(
        "/api/v1/promo-calculator/preview",
        headers={"X-Business-Id": "tenant-a"},
        json=bad_payload,
    )
    assert res.status_code == 422
