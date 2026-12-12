# Specification — Margin & ROI Promo Calculator

## Input
Per item: item_name/SKU, quantity_in_bundle, normal_unit_price, hpp_unit.
Parameter: admin_fee_rate (a), promo_bundle_price (Pb), baseline_quantity (Q0), assumed_uplift_rate (u), currency.

## Agregat
- P0 = total harga normal semua item sesuai kuantitas.
- HPP_total = total HPP semua item sesuai kuantitas.
- Pb = harga promo/bundling total.
- a = admin fee dalam desimal (8% = 0.08).
- Q0 = volume dasar input pengguna/skenario.
- u = uplift asumsi dalam desimal (20% = 0.20).

## Rumus proposal
`Net Margin = ((Pb - HPP_total - a * Pb) / Pb) * 100%`

`Laba dasar = Q0 * (P0 - HPP_total - a * P0)`

`Laba promo = Q0 * (1 + u) * (Pb - HPP_total - a * Pb)`

`Nilai diskon = Q0 * (1 + u) * (P0 - Pb)`

`ROI promo = ((Laba promo - Laba dasar) / Nilai diskon) * 100%`

ROI hanya berlaku bila Pb < P0 dan nilai diskon positif. Jika tidak, return null/not_applicable beserta penjelasan. Ini definisi operasional proposal, bukan ROI akuntansi universal.

## Validasi
- Harga, HPP, kuantitas, Q0 tidak negatif.
- Pb dan P0 >0 untuk margin.
- Admin fee rate 0–1 pada API.
- Uplift tidak negatif; batas maksimum harus dikonfigurasi.
- Gunakan Decimal/numeric untuk uang.
- Currency wajib eksplisit.
- Margin negatif tetap ditampilkan.
- Hindari pembagian nol.
- Jika Pb >= P0, ROI promo tidak berlaku.

## Output
P0, Pb, HPP_total, admin_fee_amount, net_profit_per_bundle, net_profit_margin_pct, baseline_profit, projected_promo_profit, discount_cost, promo_roi_pct/null, Q0, u, currency, calculation_version, notes.

## Riwayat
Simpan snapshot input dan output. Jangan mengubah hasil historis otomatis ketika rumus berubah; gunakan calculation_version.

## Disclaimer
“ROI dan laba promo merupakan simulasi berdasarkan volume dasar dan asumsi uplift yang Anda masukkan. Hasil bukan jaminan kenaikan penjualan atau laba aktual.”
