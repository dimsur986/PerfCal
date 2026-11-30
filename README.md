# 🫀 Perfusion Calculator

Aplikasi web mandiri (*single-file web application*) sebagai alat bantu edukasi dan kalkulasi perfusi klinis (*Cardiopulmonary Bypass / CPB*) dengan **17 modul otomatis**. Seluruh data pasien dan konfigurasi tersimpan secara lokal di browser pengguna (`localStorage`) tanpa mengirim data ke server mana pun.

---

## ✨ Fitur Utama

- **Pintu Utama & Profil Otomatis**:
  - Input identitas pasien (Nama/Inisial, No. RM, Usia dalam Tahun/Bulan/Hari, Jenis Kelamin, Berat Badan, Tinggi Badan, Hb awal, dan Volume Priming).
  - Deteksi otomatis kategori pasien (**Neonatus, Bayi, Anak, Dewasa Pria/Wanita**) untuk menentukan formula BSA (*Haycock* vs *Mosteller*), faktor EBV (*Tabel Castaneda* atau *Table 29*), serta target aliran dasar (*flow rate*).
  - Mendukung input angka desimal dengan tanda titik (`.`) maupun koma (`,`) untuk kenyamanan pengguna perangkat mobile/iOS.
- **17 Modul Kalkulator Klinis**:
  1. BSA & Blood Flow Rate (BFR) dengan interpolasi suhu hipotermia (22–37 °C) & target *sweep gas*
  2. BFR using Patient Weight (preset Dewasa, Hipotermia, Pediatrik, Neonatus)
  3. Circulating Hb & Blood Requirement (PRBC)
  4. Circulating Oncotic Pressure (COP) & Plasma/Albumin Requirement
  5. Plasma Fibrinogen during CPB
  6. Plasma Osmolarity
  7. Prime Required for Desired Hb
  8. Oxygen Dynamic Equations / Goal-Directed Perfusion ($\text{DO}_2\text{i}$, $\text{VO}_2\text{i}$, $\text{O}_2\text{ER}$)
  9. Electrolyte Correction ($\text{K}^+$, $\text{Na}^+$, $\text{HCO}_3^-$)
  10. $\text{PCO}_2$ Adjustment / Sweep Gas Flow (*Alpha-stat* & *pH-stat*)
  11. Ultrafiltration (MUF / CUF Volume)
  12. Heparin & Protamine Dosing + Heparin Sensitivity Index (HSI)
  13. Target BFR Berbasis $\text{DO}_2\text{i}$ & Rasio $\text{DO}_2\text{i}/\text{VCO}_2\text{i}$ (GDP)
  14. Panduan Ukuran Kanula Arteri (*Angled* & *Straight tip*) dan Vena (*Single/Two/Three Cannula*)
  15. Cardioplegia Dosing (*Del Nido*, *Custodiol/HTK*, *Blood Cardioplegia 4:1*) & Dampak Hemodilusi
  16. Retrograde / Venous Autologous Priming (RAP/VAP)
  17. EBV, Initial Hct & Kebutuhan Darah Donor (*Castaneda* / *Table 29*)
- **Timer Intra-CPB Real-Time**: Stopwatch independen untuk durasi **CPB**, **Cross-clamp**, dan **Interval Kardioplegia** (dengan indikator peringatan visual saat mencapai batas interval).
- **Cetak & Simpan PDF (A4)**:
  - Ringkasan Pra-CPB lengkap (*All-in-One Sheet*).
  - Cetak per modul atau gabungkan beberapa modul sekaligus dengan opsi mode hemat kertas (2 kolom).
- **Mode Gelap (Dark Mode / Mode OK)**: Tampilan kontras rendah yang nyaman digunakan di ruang operasi.

---

## 📂 Struktur Proyek

```text
.
├── index.html      # Berkas utama aplikasi (HTML, Tailwind CSS CDN, dan JavaScript)
└── README.md       # Dokumentasi proyek
```

---

## 🚀 Cara Menjalankan & Deploy di GitHub Pages

Karena aplikasi ini dibuat dalam satu berkas HTML mandiri tanpa proses *build*, Anda dapat langsung menjalankannya secara lokal maupun menghostingnya gratis melalui **GitHub Pages**:

1. Pastikan berkas utama diberi nama **`index.html`** (huruf kecil semua).
2. Buat repository baru di GitHub, lalu unggah `index.html` dan `README.md` ke cabang `main`.
3. Masuk ke menu **Settings** → **Pages** pada repository Anda.
4. Pada bagian **Build and deployment**:
   - **Source**: pilih `Deploy from a branch`
   - **Branch**: pilih `main` dan folder `/ (root)`
   - Klik **Save**
5. Tunggu 1–2 menit hingga situs aktif di `https://<username>.github.io/<nama-repository>/`.

---

## 🔒 Privasi & Penyimpanan Data

- Aplikasi berjalan 100% di sisi klien (*client-side*).
- Data pasien, timer, dan daftar lembar cetak disimpan sementara di `localStorage` browser perangkat Anda dan dapat dihapus kapan saja melalui tombol **Reset Data Pasien** atau **Kosongkan**.

---

## ⚠️ Disclaimer Klinis

> Aplikasi ini disusun hanya sebagai **alat bantu edukasi dan kalkulasi klinis**. Seluruh hasil perhitungan, ambang batas, serta rekomendasi ukuran kanula/dosis obat **wajib diverifikasi ulang** oleh klinisi atau perfusionis yang bertugas sesuai kondisi aktual pasien dan protokol standar institusi masing-masing.