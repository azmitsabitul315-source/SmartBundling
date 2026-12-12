# Smart-Bundle Analytics — Dokumen Antigravity (Fitur 3 & 4)

Paket ini adalah konteks implementasi untuk AI coding agent.

## Ruang lingkup
- Fitur 3 — Margin & ROI Promo Calculator.
- Fitur 4 — Dead-Stock Radar.

Bukan implementasi seluruh SaaS kelompok. Fitur anggota lain, billing, integrasi POS/e-commerce, autentikasi global, dan dashboard global berada di luar scope kecuali dibutuhkan sebagai interface integrasi.

## Urutan baca
1. 01_PROJECT_CONTEXT.md
2. 02_PRD_FEATURES_3_4.md
3. 03_SRS_FUNCTIONAL_NONFUNCTIONAL.md
4. 04_TECHNICAL_DESIGN.md
5. 05_DATA_MINING_SPEC_DEAD_STOCK.md
6. 06_CALCULATOR_SPEC.md
7. 07_API_AND_DATA_CONTRACT.md
8. 08_ACCEPTANCE_TESTS.md
9. 09_ANTIGRAVITY_AGENT_INSTRUCTIONS.md

## Teknologi
Proposal menyebut prototipe FastAPI + PostgreSQL. Dokumen kebutuhan menyebut frontend React atau Vue, backend FastAPI atau Django, PostgreSQL. Frontend final belum dikonfirmasi. Ikuti stack repository yang sudah ada; jangan mengganti framework.

## Prinsip wajib
- Fitur 4 memprediksi risiko penjualan rendah, bukan membuktikan stok fisik mati.
- Fitur 3 adalah kalkulasi deterministik, bukan model ML.
- HPP/admin fee perlu input pengguna atau skenario simulasi.
- Stok fisik hanya boleh berasal dari data aktual pengguna/mitra yang diizinkan.
- ROI adalah simulasi, bukan jaminan laba.
- Jangan membuat prediksi dummy jika model belum tersedia.
