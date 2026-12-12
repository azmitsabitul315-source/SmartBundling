# Project Context — Smart-Bundle Analytics

## Produk
Smart-Bundle Analytics adalah platform analitik web untuk UMKM retail, kafe/F&B, dan penjual marketplace. Dokumen ini khusus untuk implementasi pribadi **Fitur 3** dan **Fitur 4**.

## Fitur 3 — Margin & ROI Promo Calculator
Menghitung net profit margin dan ROI promo secara deterministik berdasarkan HPP, biaya admin, harga normal, harga promo/bundling, volume dasar, dan asumsi uplift yang dimasukkan pengguna. Bukan eksperimen AI/ML.

## Fitur 4 — Dead-Stock Radar
Mengklasifikasikan SKU dengan proxy risiko penjualan rendah pada horizon mendatang dari histori transaksi sebelum cutoff. Hasil bukan bukti stok fisik benar-benar mati. Kandidat fast-moving dipilih dari 20% SKU teratas menurut total kuantitas terjual pada jendela historis sebelum cutoff. Ini ranking penjualan, bukan Apriori/FP-Growth.

## Dataset penelitian
Sumber utama: UCI Online Retail (Chen, 2015), 541.909 baris transaksi, 1 Desember 2010–9 Desember 2011. Kolom: InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country. Harga menggunakan GBP; data berasal dari retailer online Inggris sehingga tidak otomatis mewakili semua UMKM Indonesia.

UCI tidak menyediakan HPP, biaya admin marketplace, stok fisik, dan tanggal peluncuran produk yang andal. Jangan mengarang nilai tersebut atau memasukkannya sebagai fitur model. HPP/admin harus diinput pengguna atau diberi label asumsi. Stok fisik hanya dari input aktual/mitra yang diizinkan.

## Integrasi kelompok
Gunakan auth, business/tenant, products, transactions, dan import pipeline existing bila tersedia. Jangan membuat login, tenant, produk, transaksi, atau pipeline import duplikat. Semua operasi wajib dibatasi tenant aktif.
