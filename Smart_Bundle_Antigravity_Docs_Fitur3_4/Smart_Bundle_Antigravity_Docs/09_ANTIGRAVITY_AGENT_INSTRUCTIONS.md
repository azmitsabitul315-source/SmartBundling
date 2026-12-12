# Instructions untuk Antigravity Agent

Kamu membantu mengimplementasikan dua modul di repository SaaS kelompok Smart-Bundle Analytics: Fitur 3 dan Fitur 4. Jangan membangun ulang seluruh SaaS dan jangan mengambil alih fitur anggota kelompok lain.

## Sebelum coding
1. Audit repository: stack, folder, auth, tenant/business, database, migrations, API conventions, UI conventions.
2. Identifikasi modul products, transactions, imports, users, businesses yang sudah ada.
3. Buat gap analysis dengan dokumen ini.
4. Tulis daftar file yang akan dibuat/diubah dan alasannya.
5. Jangan hapus/ganti file existing tanpa persetujuan.
6. Jika keputusan tidak memblokir, lanjutkan dengan asumsi tertulis.

## Aturan
- Ikuti stack existing. Proposal menyebut FastAPI + PostgreSQL; frontend belum final.
- Gunakan auth dan tenant context existing. Jangan buat login/tenant kedua.
- Jangan duplikasi produk, transaksi, atau import pipeline.
- Tenant ID ditentukan server-side dari auth context.
- Gunakan Decimal/numeric untuk uang.
- Pisahkan router, schema, service, domain logic, repository, ML inference.
- Tambahkan migration, tests, error handling, dokumentasi.
- Jangan hardcode data demo seolah nyata.
- Jangan mengarang prediksi ketika model belum tersedia.

## Fitur 3
Ikuti formula persis di `06_CALCULATOR_SPEC.md`. HPP/admin adalah input pengguna/asumsi berlabel. ROI adalah simulasi. Simpan calculation_version. Jangan ubah definisi ROI tanpa persetujuan.

## Fitur 4
Ikuti `05_DATA_MINING_SPEC_DEAD_STOCK.md`. Label default <=2 unit selama 60 hari setelah cutoff. Fitur hanya dari masa lalu. B1 no-sales >=30 hari; sensitivitas 15/30/45. Model Logistic Regression, Random Forest, XGBoost. Temporal split; SMOTE hanya training fold. Stok sintetis tidak masuk model. Fast-moving top 20% volume historis, bukan association rules. Output adalah proxy risiko penjualan rendah.

## Tahapan kerja
1. Audit repository dan rencana.
2. Integrasi database/shared entities.
3. Calculator domain service + unit tests.
4. Calculator API, UI, history.
5. Dead-stock preprocessing/feature engineering + tests.
6. Training/evaluation pipeline dan model registry.
7. Inference API, UI, fast-moving pairing.
8. Integration, security, performance tests.
9. Dokumentasi run/demo.

Pada tiap fase, laporkan perubahan, file dibuat/diubah, test dijalankan, hasil lulus/gagal. Jangan klaim selesai jika test belum dijalankan.

## Output pertama
Sebelum mengubah kode, berikan:
1. Ringkasan arsitektur repo saat ini.
2. Komponen existing yang akan dipakai ulang.
3. Gap analysis.
4. Rencana implementasi bertahap.
5. Keputusan yang perlu dikonfirmasi.

Tunggu persetujuan sebelum perubahan besar.
