# Rumusan Masalah dan Nilai Tambah Proyek C

**Judul:** Kalibrasi Model Suhu Modul PV (NOCT/Faiman vs ODE Dinamis) dengan Data Terukur dan Rugi Energi di Iklim Tropis Indonesia  
**Kelompok C:** Siti Sarah, Lilis Japong, Andi Zulfikar Anope, Sahrul Wantogia

## 1. Latar Belakang
Kinerja modul fotovoltaik (PV) sangat dipengaruhi oleh suhu operasional sel. Kenaikan suhu di atas kondisi uji standar ($25\,^\circ\text{C}$) menurunkan daya keluaran modul sebesar koefisien suhu daya ($\gamma_P \approx -0{,}4\%/^\circ\text{C}$). Dalam simulasi energi surya, model *steady-state* sederhana seperti NOCT dan Faiman sering digunakan tanpa mempertimbangkan kapasitas termal modul (dinamika transien akibat perubahan cepat iradiasi awan), padahal iklim tropis Indonesia memiliki suhu ambien tinggi dan tutupan awan yang fluktuatif.

## 2. Rumusan Masalah
1. Model suhu modul PV mana yang paling akurat terhadap data pengukuran lapangan (*PV Module Operating Temperature* 1 tahun): model *steady-state* (NOCT dan Faiman) atau model ODE dinamis orde-1 (*RK4/solve_ivp*)?
2. Berapa parameter optimal model termal ($u_0, u_1$) setelah dikalibrasi menggunakan metode `least_squares`?
3. Berapa besar estimasi rugi energi akibat suhu operasional modul PV di beberapa lokasi iklim tropis Indonesia (Gorontalo, Jakarta, Surabaya, Makassar) menggunakan data cuaca Open-Meteo ERA5?

## 3. Data dan Metode Ringkas
- **Data Terukur:** Dataset terbuka *PV Module Operating Temperature* (Sandia PSEL / PVPMC, DOI: `10.21948/2204673`) berisi iradiansi, suhu udara, kecepatan angin, dan suhu modul terukur selama 1 tahun.
- **Data Iklim Indonesia:** Data per jam Open-Meteo ERA5 (`shortwave_radiation`, `temperature_2m`, `wind_speed_10m`) untuk 4 kota di Indonesia.
- **Evaluasi:** Perbandingan akurasi model menggunakan metrik galat **RMSE** dan **MAE**, serta perhitungan persentase rugi energi akibat suhu antar-lokasi.

## 4. Nilai Tambah Proyek
1. **Kalibrasi berbasis data terbuka terukur:** Menghindari pemakaian konstanta generik yang kurang akurat di lapangan.
2. **Perbandingan dinamis vs *steady-state*:** Mengukur seberapa besar efek inersia termal modul saat kondisi iradiasi berubah cepat.
3. **Konteks iklim tropis Indonesia:** Memberikan gambaran kuantitatif rugi energi termal antar-kota di Indonesia dengan skrip yang sepenuhnya dapat dijalankan ulang (*reproducible*).
