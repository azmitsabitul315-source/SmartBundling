# Data Mining Specification — Dead-Stock Radar

## Target
- Kelas 1 (`dead_slow_proxy`): total kuantitas terjual <=2 unit pada horizon setelah cutoff.
- Kelas 0 (`normal`): total kuantitas terjual >2 unit.
Default horizon 60 hari. Ini proxy risiko penjualan rendah, bukan verifikasi stok fisik.

## Dataset
UCI Online Retail (Chen, 2015), 541.909 baris, 1 Desember 2010–9 Desember 2011. Kolom: InvoiceNo, StockCode, Description, Quantity, InvoiceDate, UnitPrice, CustomerID, Country. Mata uang GBP dan konteks retailer Inggris.

## Preprocessing
- Kolom wajib: InvoiceNo, StockCode, Quantity, InvoiceDate.
- CustomerID kosong masih dapat dipakai untuk agregasi SKU jika kolom wajib valid.
- Hapus duplikat identik dan laporkan jumlah aktual.
- Kecualikan InvoiceNo awalan C, Quantity/UnitPrice <=0.
- Periksa kode non-produk seperti POST, DOT, M, BANK CHARGES.
- StockCode identitas SKU utama.
- Outlier grosir diperiksa; winsorization jika dipakai harus fit pada training fold.
- Jangan mengisi HPP, admin fee, atau stok fisik palsu.

## Feature engineering
Semua dihitung per SKU hanya dari transaksi sebelum cutoff:
- recency_days
- txn_count_30d/60d/90d
- qty_sum_30d/60d/90d
- sales_trend_slope
- sales_interval_mean
- sales_interval_cv
- ringkasan unit price
- catalog_age_days hanya jika tanggal pertama terlihat dapat dihitung; ini bukan tanggal peluncuran sebenarnya.

Jangan gunakan penjualan horizon target sebagai fitur, stok sintetis, days-of-coverage sintetis, atau informasi masa depan.

## Label sensitivity
Uji threshold 1, 2, 5 unit dan horizon 30, 60, 90 hari. SKU tanpa histori memadai diberi insufficient_history.

## Baseline
B1: tandai SKU bila tidak ada penjualan valid >=30 hari sebelum cutoff. Sensitivitas 15/30/45 hari.
B2: proposal menyebut ABC-XYZ. Definisi batas ABC dan ukuran variabilitas XYZ harus ditentukan dan didokumentasikan sebelum B2 diklaim terimplementasi.

## Model
Logistic Regression, Random Forest, XGBoost. Scaling/encoding/transforms di-fit pada training fold. Bandingkan no resampling, class weight, dan SMOTE hanya pada training fold.

## Temporal evaluation
Gunakan rolling-origin/time-based split, bukan random split:
- Validation cutoff day 180; label days 181–240.
- Test 1 cutoff day 240; label days 241–300.
- Test 2 cutoff day 300; label days 301–360.
Pastikan label training selesai sebelum horizon validasi/test dimulai. Untuk test origin kedua, training cutoffs dapat 90, 120, 150, 180; label training terakhir harus selesai sebelum periode target test. Laporkan hanya fold yang valid.

## Leakage prevention
Fitur hanya dari sebelum cutoff. Label hanya dari sesudah cutoff. Scaling, encoding, winsorization, feature selection, threshold tuning, dan SMOTE hanya fit pada training. Validation/test tidak di-resample dan tidak dipakai memilih transformasi.

## Evaluation
Precision, recall kelas dead/slow, F1, PR-AUC, ROC-AUC, confusion matrix. Recall penting untuk meminimalkan false negative. Bandingkan terhadap B1/B2. Target proposal awal: F1 rata-rata >=5 percentage points di atas B1 dan recall tidak lebih rendah dari B1; target ini bukan hasil yang dijamin. Bandingkan PR-AUC dengan prevalence kelas.

## Explainability
Feature importance/SHAP untuk kontribusi model, bukan sebab-akibat.

## Inference output
SKU, risk_score, predicted_class, recency, ringkasan historis, cutoff, horizon, model_version, status. Jangan tampilkan skor jika model tidak mendukung probabilitas yang bermakna.

## Fast-moving pairing
Ranking 20% SKU teratas berdasarkan total kuantitas historis sebelum cutoff. Hindari SKU yang sama sebagai pasangannya. Ini bukan Apriori/FP-Growth. Jika kandidat tidak ada, kembalikan kosong/null.

## Model metadata
Simpan model/version, data reference/hash, feature schema version, training timestamp, cutoff strategy, label threshold, metrics per fold, seed, artifact path. Hanya model tervalidasi dan kompatibel yang aktif.
