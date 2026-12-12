# PRD — Fitur 3 & Fitur 4

## Tujuan
1. Membantu UMKM mengenali SKU dengan indikasi risiko penjualan rendah.
2. Membantu UMKM mengevaluasi harga promo/bundling setelah HPP dan biaya admin.

## Pengguna
Pemilik/pengelola UMKM retail, kafe/F&B, dan penjual marketplace yang memiliki histori transaksi serta dapat memasukkan parameter biaya.

## User stories
### Fitur 4
- Saya ingin melihat SKU dengan risiko penjualan rendah.
- Saya ingin mengetahui skor/kelas risiko dan indikator historisnya.
- Saya ingin melihat kandidat fast-moving untuk dipertimbangkan sebagai pasangan promo.
- Saya ingin mengetahui cutoff, horizon, dan keterbatasan prediksi.

### Fitur 3
- Saya ingin memasukkan HPP dan biaya admin.
- Saya ingin membandingkan harga normal dan harga promo.
- Saya ingin mengubah volume dasar dan asumsi uplift.
- Saya ingin menyimpan dan membandingkan simulasi.

## MVP Fitur 4
- Gunakan transaksi bersih dari modul data bersama.
- Agregasi fitur pada tingkat SKU dan cutoff.
- Baseline: tidak ada penjualan valid selama >=30 hari.
- Inference menggunakan model tervalidasi.
- Tampilkan kelas/skor risiko, kandidat fast-moving, tanggal cutoff, horizon, dan versi model.
- Tampilkan status insufficient history bila data tidak cukup.

## MVP Fitur 3
- Input satu atau lebih item, kuantitas, harga normal, HPP.
- Input admin fee, harga promo, volume dasar Q0, asumsi uplift u.
- Hitung net profit margin, laba dasar, laba promo, nilai diskon, ROI promo.
- Validasi input, simpan simulasi, tampilkan riwayat.

## Di luar scope
Integrasi POS/e-commerce, Apriori/FP-Growth, dynamic pricing, prediksi konversi, billing SaaS, klaim pencairan stok, dan klaim kenaikan profit aktual.

## UX
Gunakan istilah bisnis sederhana. Bedakan data aktual, input pengguna, dan asumsi. Mata uang harus eksplisit. Jangan tampilkan stok fisik jika sumbernya tidak tersedia. ROI wajib diberi disclaimer simulasi.

## Risiko
- Data kurang: tampilkan laporan validasi.
- Model belum siap: tampilkan model_not_available, bukan prediksi dummy.
- Data stok tidak ada: gunakan istilah risiko penjualan rendah.
- Tenant leak: semua query dibatasi tenant di backend.
