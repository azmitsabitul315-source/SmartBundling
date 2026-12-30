# Team Architecture & Integration Guide — Smart-Bundle Analytics

Dokumen ini menjadi acuan bersama seluruh anggota tim (dan AI coding agent masing-masing) agar pengembangan paralel **Fitur 1–8** tetap modular, bebas konflik, dan siap digabungkan ke `main` hingga **product deployment**.

---

## 1. Stack Teknologi Resmi

| Lapisan | Teknologi | Catatan |
| :--- | :--- | :--- |
| **Backend API** | **Python 3.13 + FastAPI + Pydantic v2** | Prefix semua endpoint: `/api/v1/...` |
| **ORM & Migrasi** | **SQLAlchemy 2.x + Alembic** | Schema wajib PostgreSQL-first |
| **Database** | **SQLite** (dev/test lokal) → **PostgreSQL 16** (staging/prod via `DATABASE_URL`) | Disediakan `docker-compose.yml` PostgreSQL |
| **ML / Data** | **pandas, numpy, scikit-learn, imbalanced-learn, xgboost, mlxtend** | Training offline terpisah dari request API |
| **Frontend SPA** | **React + Vite + TypeScript + Tailwind CSS** (`frontend/`) | Modular per fitur (`src/features/<fitur>/`) |

---

## 2. Struktur Folder Repository

```text
SmartBundling/
├── .env.example
├── docker-compose.yml
├── README.md
├── docs/
│   └── TEAM_ARCHITECTURE.md
├── backend/
│   ├── Dockerfile
│   ├── pyproject.toml
│   ├── requirements.txt
│   ├── alembic.ini
│   ├── alembic/versions/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/            # config, database, logging, tenant, ports/
│   │   ├── models/          # ORM SQLAlchemy per modul fitur
│   │   ├── schemas/         # Pydantic request/response schemas
│   │   ├── repositories/    # Query database (WAJIB tenant-scoped)
│   │   ├── domain/          # Logika bisnis murni (tanpa FastAPI/DB)
│   │   ├── services/        # Orkestrasi use case
│   │   ├── ml/              # Pipeline training offline & inference
│   │   └── api/routes/      # FastAPI routers (/api/v1/...)
│   └── tests/
└── frontend/
    └── src/
        ├── api/             # HTTP client bersama
        ├── types/           # TypeScript contracts
        └── features/        # Komponen terisolasi per fitur
```

---

## 3. Peta Kepemilikan 8 Fitur (Anti-Duplikasi)

Setiap anggota bekerja di **branch fitur masing-masing** dan hanya menyentuh modul/tabel yang menjadi tanggung jawabnya. **Jangan menduplikasi** modul inti (`auth`, `businesses`, `products`, `transactions`, `imports`) atau fitur milik anggota lain.

| Fitur | Nama | PIC | Branch Disarankan | Prefix API `/api/v1/...` | Tabel DB Milik Fitur |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **F1** | Integrasi & Impor Data Transaksi | Seluruh Anggota (Shared Core) | `feat/fitur-1-core-import` | `/auth`, `/businesses`, `/imports`, `/transactions` | `users`, `businesses`, `products`, `transactions`, `import_jobs` |
| **F2** | Smart-Bundle Engine (Apriori / FP-Growth) | Alif Khiar Yudhistiro | `feat/fitur-2-smart-bundle` | `/bundles` | `bundle_runs`, `bundle_recommendations` |
| **F3** | Margin & ROI Promo Calculator | M. Tsabitul Azmi | `feat/fitur-3-4-promo-deadstock` | `/promo-calculator` | `promo_simulations` |
| **F4** | Dead-Stock Radar | M. Tsabitul Azmi | `feat/fitur-3-4-promo-deadstock` | `/dead-stock` | `dead_stock_runs`, `dead_stock_predictions`, `ml_model_registry` |
| **F5** | Dashboard Analitik UMKM | Muhammad Cealvin | `feat/fitur-5-dashboard` | `/dashboard` | *(agregasi read-only dari F1–F4)* |
| **F6** | AI Dynamic Pricing | Muhammad Rafli Nasywa A. | `feat/fitur-6-dynamic-pricing` | `/dynamic-pricing` | `pricing_runs`, `pricing_recommendations` |
| **F7** | Predictive Promo Strategy | Fandi Gilang Angkasa | `feat/fitur-7-predictive-promo` | `/promo-strategy` | `promo_strategy_predictions` |
| **F8** | Weekly Automated Digest | Mohammad Iqbal Budi R. | `feat/fitur-8-weekly-digest` | `/digest` | `digest_preferences`, `digest_logs` |

---

## 4. Kontrak Integrasi Bersama

### 4.1 Auth & Tenant Isolation (`TenantContext`)
- **Aturan Wajib**: Semua endpoint dan query database **wajib** dibatasi `business_id` milik tenant aktif.
- **Jangan pernah** membaca atau memercayai `business_id` dari request body/query frontend.
- Gunakan dependency server-side `get_current_tenant()` yang mengembalikan `TenantContext(business_id, user_id)`:
  - Selama modul auth JWT dari F1/Core belum merge ke `main`, gunakan mode lokal `AUTH_MODE=dev_header` (membaca header `X-Business-Id` & `X-User-Id`, mengembalikan `401` jika kosong).
  - Setelah modul auth JWT siap, seluruh fitur cukup menggunakan dependency `get_current_tenant()` yang sama (satu titik swap).

### 4.2 Skema Transaksi Ternormalisasi dari F1 (`TransactionRepositoryPort`)
Fitur analitik (F2, F4, F5, F6, F8) membaca transaksi melalui kontrak standar berikut:
- `business_id: str`
- `invoice_no: str`
- `stock_code: str` (identitas SKU utama)
- `description: str | None`
- `quantity: int`
- `invoice_date: datetime` (timezone-aware UTC)
- `unit_price: Decimal`
- `customer_id: str | None` *(opsional; jangan dibuang saat kosong untuk agregasi SKU, dan jangan dilog)*
- `country: str | None`

**Standar Pembersihan Transaksi (ETL F1 & Analitik)**:
- Kecualikan `invoice_no` berawalan `"C"` (retur/pembatalan).
- Kecualikan `quantity <= 0` atau `unit_price <= 0`.
- Hapus duplikat identik dan catat jumlahnya di laporan ETL.
- Kecualikan kode non-produk (`POST`, `DOT`, `M`, `BANK CHARGES`, dll.).
- Jangan pernah mengisi nilai HPP, biaya admin, atau stok fisik sintetis seolah-olah data aktual.

### 4.3 Integrasi Antar-Fitur
- **F2, F6, F7 → F3**: Gunakan fungsi domain deterministik `calculate_promo_metrics()` (berbasis `Decimal`) untuk mengecek kelayakan margin kontribusi setelah HPP & biaya admin, serta simulasi ROI.
- **F4 → F5 & F8**:
  - Output F4 adalah **proxy risiko penjualan rendah** (`low_sales_risk_proxy_not_physical_dead_stock`), **bukan** verifikasi stok fisik mati.
  - Empat segmen inventaris yang konsisten di F4 & F5:
    1. `fast_moving` (20% SKU teratas berdasarkan total kuantitas penjualan historis sebelum cutoff)
    2. `normal`
    3. `dead_slow_proxy` (prediksi `<= 2` unit pada horizon 60 hari pasca-cutoff)
    4. `inactive_90d` (tidak ada transaksi valid selama 90 hari sebelum cutoff — tidak masuk prediksi ML)
  - Jika artifact model ML tervalidasi belum tersedia, F4 mengembalikan status `model_not_available` (jangan pernah membuat prediksi dummy).

---

## 5. Aturan Database & Alembic (Production-Ready)

1. **Tipe Kolom PostgreSQL-First** agar jalan mulus di SQLite lokal maupun PostgreSQL production:
   - Uang/harga/skor presisi: `Numeric(18, 4)` (atau `Numeric(10, 6)` untuk probabilitas), pakai `Decimal` di Python — **jangan `float`**.
   - Waktu: `DateTime(timezone=True)` (UTC).
   - Payload fleksibel: `JSON().with_variant(JSONB(), "postgresql")`.
   - Primary Key: UUID `String(36)`.
2. **Aturan Migrasi Alembic**:
   - **Jangan pernah** mengedit file migrasi yang sudah dibuat anggota lain.
   - Setiap fitur membuat file revisi baru di `backend/alembic/versions/`.
   - Jika dua branch fitur masing-masing menambah revisi paralel saat merge ke `main`, jalankan `alembic merge heads -m "merge feature migrations"` sebelum `alembic upgrade head`.
3. **Environment**:
   - Koneksi DB selalu dibaca dari `DATABASE_URL` di `.env` (jangan hardcode kredensial).

---

## 6. Aturan Git & Checklist untuk AI Coding Agent

- **Jangan push langsung kode fitur mentah ke `main`**: kerjakan di branch fitur masing-masing (`feat/fitur-<nomor>-<nama>`), lalu ajukan Pull Request ke `main`.
- **File yang wajib tetap lokal (ter-ignore di `.gitignore`)**: `.env`, `.venv/`, `*.db`, `*.sqlite`, `node_modules/`, `data/raw/`, `data/processed/`, `ml_artifacts/`, `*.joblib`, `*.pkl`.

**Checklist singkat sebelum AI agent mulai coding di fitur Anda:**
1. Pastikan posisi branch adalah `feat/fitur-...` terbaru yang sudah sinkron dengan `main`.
2. Baca file ini (`docs/TEAM_ARCHITECTURE.md`) untuk memastikan lokasi folder, prefix API, nama tabel, dan kontrak `TenantContext` / `TransactionRepositoryPort`.
3. Pisahkan `api/routes/` → `services/` → `domain/` → `repositories/` → `models/`, dan lengkapi unit + integration tests (termasuk uji isolasi tenant).
4. Jalankan `pytest` dan linter (`ruff check`) sebelum commit & push.
