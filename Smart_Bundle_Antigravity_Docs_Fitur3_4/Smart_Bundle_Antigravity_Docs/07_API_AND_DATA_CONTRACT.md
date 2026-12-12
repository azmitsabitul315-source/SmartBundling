# API & Data Contract (Proposed)

Endpoint berikut usulan awal. Cocokkan dengan API existing; jangan membuat route duplikat. Business ID berasal dari auth context server-side, bukan body request.

## Fitur 3
`POST /api/v1/promo-calculator/preview`

Request:
```json
{
  "currency": "IDR",
  "admin_fee_rate": 0.08,
  "promo_bundle_price": "42000",
  "baseline_quantity": "100",
  "assumed_uplift_rate": 0.20,
  "items": [
    {"item_name": "Kopi Susu", "quantity": "1", "normal_unit_price": "25000", "hpp_unit": "12000"},
    {"item_name": "Roti Coklat", "quantity": "1", "normal_unit_price": "22000", "hpp_unit": "10000"}
  ]
}
```
`POST /api/v1/promo-calculator/simulations` simpan; `GET /api/v1/promo-calculator/simulations` riwayat; `GET /api/v1/promo-calculator/simulations/{id}` detail tenant aktif.

## Fitur 4
`POST /api/v1/dead-stock/runs`
```json
{"cutoff_date": "YYYY-MM-DD", "horizon_days": 60, "model_version": "active"}
```
Response ringkas:
```json
{
  "run_id": "server-generated-id",
  "status": "completed",
  "cutoff_date": "YYYY-MM-DD",
  "horizon_days": 60,
  "model_version": "version",
  "interpretation": "low_sales_risk_proxy_not_physical_dead_stock",
  "summary": {"sku_count": 0, "high_risk_count": 0, "insufficient_history_count": 0}
}
```
`GET /api/v1/dead-stock/runs` riwayat; `GET /api/v1/dead-stock/runs/{id}` detail; `GET /api/v1/dead-stock/runs/{id}/products` daftar terpaginasikan.

## Prediction item shape
```json
{
  "sku": "SKU-001",
  "risk_score": 0.82,
  "predicted_class": 1,
  "recency_days": 45,
  "qty_sum_30d": 0,
  "qty_sum_60d": 1,
  "fast_moving_candidates": ["SKU-015"],
  "status": "predicted"
}
```
Contoh hanya bentuk payload, bukan hasil nyata.

## Error
400 invalid input; 401 unauthenticated; 403/404 unauthorized resource (ikuti konvensi aplikasi); 422 schema validation; 500 unexpected error tanpa stack trace ke user.

## Tenant isolation
Semua read/update/delete harus tenant-scoped. Jangan mempercayai tenant ID dari frontend.
