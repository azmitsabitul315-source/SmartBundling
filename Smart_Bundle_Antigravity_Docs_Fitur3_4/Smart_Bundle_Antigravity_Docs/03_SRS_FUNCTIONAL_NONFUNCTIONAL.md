# SRS — Fitur 3 & 4

## Functional requirements bersama
- FR-COM-01: Gunakan auth dan business/tenant context aplikasi utama.
- FR-COM-02: Semua query dan operasi dibatasi business_id aktif.
- FR-COM-03: Gunakan transaksi/produk/import bersama bila sudah tersedia.
- FR-COM-04: Data tersimpan memiliki created_at, updated_at, dan tenant owner.
- FR-COM-05: Validasi menampilkan pesan yang mudah dipahami.

## Fitur 3
- FR-03-01: Buat simulasi satu atau lebih item.
- FR-03-02: Setiap item memiliki nama/SKU, kuantitas, harga normal, HPP.
- FR-03-03: Input persentase biaya admin.
- FR-03-04: Input harga promo/bundling.
- FR-03-05: Input volume dasar Q0 dan uplift u.
- FR-03-06: Hitung net margin, laba dasar, laba promo, nilai diskon, ROI.
- FR-03-07: Tolak input negatif/tidak valid dan cegah pembagian nol.
- FR-03-08: Simpan dan tampilkan riwayat simulasi tenant.
- FR-03-09: Beri label bahwa ROI adalah simulasi.

## Fitur 4
- FR-04-01: Agregasi transaksi valid pada tingkat SKU.
- FR-04-02: Fitur historis hanya dari transaksi sebelum cutoff.
- FR-04-03: Label masa depan hanya untuk training/evaluasi, bukan inference.
- FR-04-04: Baseline B1: tidak ada penjualan valid >=30 hari sebelum cutoff.
- FR-04-05: Inference memakai model terlatih dengan metadata versi.
- FR-04-06: Tampilkan skor/kelas risiko jika model tersedia.
- FR-04-07: Fast-moving = 20% SKU teratas berdasarkan kuantitas historis.
- FR-04-08: SKU tidak boleh dipasangkan dengan dirinya sendiri.
- FR-04-09: Tampilkan cutoff, horizon, model version, keterbatasan.
- FR-04-10: Jika data/model tidak cukup, tampilkan status dan alasan.
- FR-04-11: Simpan snapshot hasil analisis.

## Non-functional requirements
- NFR-01: Otorisasi server-side di setiap endpoint.
- NFR-02: Isolasi tenant wajib.
- NFR-03: Minimalkan data pribadi; CustomerID tidak perlu disimpan bila tidak diperlukan.
- NFR-04: Target awal ribuan baris <60 detik, harus dibenchmark.
- NFR-05: Kegagalan proses dicatat, bukan ditampilkan sebagai sukses.
- NFR-06: Reproducibility: catat versi model, schema fitur, cutoff, dataset, seed.
- NFR-07: Jelaskan indikator dan keterbatasan prediksi.
- NFR-08: Pisahkan API, service, domain logic, repository, dan ML inference.
- NFR-09: Ikuti konvensi repository.
- NFR-10: Simpan snapshot input/output dan versi rumus.
