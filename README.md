# Smart-Bundle Analytics

Platform analitik web berbasis data untuk membantu UMKM mengelola strategi **bundling produk**, **evaluasi margin & ROI promo**, **deteksi risiko penjualan rendah (dead-stock radar)**, **dynamic pricing**, **strategi promo**, dan **ringkasan otomatis mingguan**.

> **Panduan Arsitektur & Kontrak Tim:** Sebelum mulai coding (atau mengarahkan AI coding agent), wajib baca [docs/TEAM_ARCHITECTURE.md](docs/TEAM_ARCHITECTURE.md) agar seluruh fitur (F1–F8) memakai stack, struktur folder, aturan database, dan kontrak integrasi yang seragam.

## Stack Teknologi
- **Backend**: Python 3.13, FastAPI, SQLAlchemy 2.x, Alembic, Pydantic v2, Pytest
- **Database**: SQLite (dev/test lokal) → PostgreSQL 16 (staging/production via `DATABASE_URL` & `docker-compose.yml`)
- **Frontend**: React + Vite + TypeScript + Tailwind CSS (`frontend/`)
- **ML / Analytics**: `pandas`, `numpy`, `scikit-learn`, `imbalanced-learn`, `xgboost`, `mlxtend`

## Peta Fitur & Branch Kolaborasi
1. **Fitur 1 — Integrasi & Impor Data Transaksi** *(Shared Core)*
2. **Fitur 2 — Smart-Bundle Engine** (`feat/fitur-2-smart-bundle`)
3. **Fitur 3 — Margin & ROI Promo Calculator** (`feat/fitur-3-4-promo-deadstock`)
4. **Fitur 4 — Dead-Stock Radar** (`feat/fitur-3-4-promo-deadstock`)
5. **Fitur 5 — Dashboard Analitik UMKM** (`feat/fitur-5-dashboard`)
6. **Fitur 6 — AI Dynamic Pricing** (`feat/fitur-6-dynamic-pricing`)
7. **Fitur 7 — Predictive Promo Strategy** (`feat/fitur-7-predictive-promo`)
8. **Fitur 8 — Weekly Automated Digest** (`feat/fitur-8-weekly-digest`)

## Alur Kerja Kolaborasi Git
1. **`main`**: Branch utama yang stabil (berisi panduan arsitektur tim dan kode fitur yang sudah lolos review).
2. **Feature Branches**: Setiap anggota bekerja di branch masing-masing yang dibuat dari `main`:
   ```bash
   git checkout main
   git pull origin main
   git checkout -b feat/fitur-<nomor>-<nama>
   ```
3. **Pull Request & Merge**: Setelah lulus test dan lint, push ke branch fitur masing-masing lalu buat Pull Request ke `main`.
4. **Aturan Kebersihan Repo**: Jangan pernah commit `.env`, `.venv/`, `*.db`, `data/raw/`, atau `ml_artifacts/` (sudah diatur di `.gitignore`).
