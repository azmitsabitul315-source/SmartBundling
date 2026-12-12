# Smart-Bundle Analytics

Repository kolaborasi tim untuk platform **Smart-Bundle Analytics**.

> **Status saat ini:** Inisialisasi repository awal (stack backend/frontend akan dikonfirmasi dan disepakati bersama tim sebelum implementasi kode aplikasi).

## Dokumentasi Fitur 3 & 4
Seluruh spesifikasi konteks, PRD, SRS, desain teknis, data mining, kalkulator, kontrak API, dan acceptance tests untuk Fitur 3 & 4 tersedia di:
- [Smart_Bundle_Antigravity_Docs/00_README.md](Smart_Bundle_Antigravity_Docs_Fitur3_4/Smart_Bundle_Antigravity_Docs/00_README.md)

## Alur Kerja Kolaborasi Git
1. **`main`**: Branch utama yang hanya berisi kode stabil hasil review dan merge oleh maintainer/owner repository.
2. **Feature Branches**: Setiap anggota tim membuat branch terpisah dari `main` sesuai tanggung jawab fiturnya, misalnya:
   - `feat/fitur-3-4-promo-deadstock` (Fitur 3 — Margin & ROI Promo Calculator dan Fitur 4 — Dead-Stock Radar)
3. **Pull Request & Merge**: Anggota melakukan `push` ke branch masing-masing, lalu maintainer/owner melakukan review dan merge ke `main`.

## Langkah Menghubungkan ke GitHub
Setelah membuat repository kosong di GitHub (tanpa README/gitignore bawaan GitHub), hubungkan dan push branch `main`:
```bash
git remote add origin <URL_REPO_GITHUB>
git push -u origin main
```
Lalu buat branch kerja untuk Fitur 3 & 4:
```bash
git checkout -b feat/fitur-3-4-promo-deadstock
```
