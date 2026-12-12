# Acceptance Criteria & Test Plan

## Fitur 3
- [ ] Satu item dan bundel multi-item dapat dihitung.
- [ ] P0 dan HPP_total dikalikan kuantitas item dengan benar.
- [ ] Admin fee untuk laba dasar dihitung dari P0; untuk laba promo dari Pb.
- [ ] Margin dan ROI sesuai rumus dokumen kalkulator.
- [ ] Pb >= P0 menghasilkan ROI not_applicable.
- [ ] Input negatif/invalid ditolak; division by zero dicegah.
- [ ] Perhitungan uang memakai Decimal/numeric.
- [ ] Riwayat hanya dapat diakses tenant pemilik.
- [ ] Disclaimer simulasi tampil.

### Test fixture manual
Input:
- Item A qty 1, harga normal 25.000, HPP 12.000.
- Item B qty 1, harga normal 22.000, HPP 10.000.
- Admin 8% (0.08), Pb 42.000, Q0 100, uplift 20% (0.20).

Expected:
- P0 = 47.000
- HPP_total = 22.000
- admin fee promo/bundel = 3.360
- laba promo per bundel = 16.640
- net margin = 39.6190476%
- laba dasar total = 2.124.000
- laba promo total = 1.996.800
- nilai diskon = 600.000
- ROI promo = -21.2%

## Fitur 4
- [ ] Fitur historis hanya memakai transaksi sebelum cutoff.
- [ ] Label masa depan hanya dipakai training/evaluasi.
- [ ] SKU tanpa histori cukup diberi insufficient_history.
- [ ] B1 no-sales >=30 hari berfungsi; sensitivitas 15/30/45 dapat diuji.
- [ ] Inference memakai artifact tervalidasi.
- [ ] Tanpa artifact, sistem tidak memberi prediksi dummy.
- [ ] Fast-moving top 20% berdasar kuantitas historis.
- [ ] SKU tidak dipasangkan dengan dirinya sendiri.
- [ ] UI menyebut low-sales-risk proxy, bukan dead stock fisik terverifikasi.
- [ ] Run menyimpan cutoff, horizon, model version.
- [ ] Tenant isolation diuji.

## Test categories
Unit tests; integration tests; temporal/leakage tests; UI tests; performance benchmark; security/tenant tests.

## Release gate
Jangan menyatakan fitur selesai sebelum acceptance criteria wajib lulus dan hasil test dilaporkan.
