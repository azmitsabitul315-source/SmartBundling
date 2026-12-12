# Technical Design — Fitur 3 & 4

## Arsitektur
Ikuti repository kelompok. Proposal menyebut FastAPI + PostgreSQL untuk prototipe. Frontend final belum dipastikan. Pisahkan presentation, API, application services, domain logic, ML layer, dan persistence.

## Modul konseptual
```text
api/routes/
  promo_calculator.py
  dead_stock.py
schemas/
  promo_calculator.py
  dead_stock.py
services/
  promo_calculator_service.py
  dead_stock_service.py
domain/
  pricing/calculator.py
  inventory/baseline.py
  inventory/fast_moving.py
ml/dead_stock/
  preprocessing.py
  features.py
  inference.py
  model_registry.py
repositories/
  promo_simulation_repository.py
  dead_stock_repository.py
tests/
```
Nama dan lokasi menyesuaikan pola existing; jangan memaksakan struktur ini bila repo punya pola setara.

## Persistence konseptual
Gunakan tabel existing bila tersedia. Kandidat entitas tambahan:
- promo_simulations: business_id, name, input_payload, output_payload, currency, calculation_version, created_by, created_at.
- dead_stock_runs: business_id, cutoff_date, horizon_days, model_version, dataset_reference, status, summary, created_at.
- dead_stock_predictions: run_id, business_id, product_id/SKU, risk_score, predicted_class, feature_snapshot.
- ml_model_registry: model/version, artifact_uri, feature_schema_version, trained_at, metrics, status.

Semua data harus tenant-scoped. Jangan duplikasi products, transactions, users, businesses, imports.

## Data types
Gunakan Decimal/numeric untuk uang. Tentukan format persen konsisten (API desimal 0–1). Timestamp timezone-aware. Currency eksplisit.

## Alur Fitur 3
UI -> API validation -> tenant context -> calculator service -> persist snapshot (jika disimpan) -> response breakdown.

## Alur Fitur 4
Pilih cutoff -> ambil transaksi tenant -> feature builder dari masa lalu -> model registry -> inference -> ranking fast-moving -> simpan run/snapshot -> UI.

## Training vs inference
Training/evaluasi adalah job offline terpisah. Request UI hanya menjalankan inference model tervalidasi. Jika artifact belum tersedia, tampilkan status model belum tersedia.

## Logging
Catat request/run ID, business ID, durasi, jumlah baris, cutoff, horizon, versi model, status/error. Jangan log seluruh data pelanggan tanpa kebutuhan.
