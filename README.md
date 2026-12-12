# Kalibrasi Model Suhu Modul PV dan Analisis Rugi Energi di Iklim Tropis Indonesia

Proyek UAS Mata Kuliah Komputasi Energi — **Kelompok C**

## Pertanyaan Penelitian
Model suhu modul PV mana (steady-state NOCT/Faiman vs ODE dinamis) yang paling akurat terhadap data terukur, dan berapa besar rugi energi akibat suhu operasional modul di iklim tropis Indonesia?

## Anggota Kelompok C
- **Siti Sarah** (`README.md`, `CONTRIBUTING.md`)
- **Lilis Japong** (`src/data_loader.py`)
- **Andi Zulfikar Anope** (`src/thermal_model.py`)
- **Sahrul Wantogia** (`notebooks/01_eksplorasi.ipynb`)

## Sumber Data
1. **PV Module Operating Temperature** (1 tahun, DOI: `10.21948/2204673`)
2. **Open-Meteo ERA5** (data meteorologi per jam untuk 3–5 lokasi di Indonesia)

## Struktur Repositori
- `src/`: Skrip pengunduhan data dan pemodelan termal PV
- `notebooks/`: Eksplorasi data (EDA) dan eksperimen kalibrasi
- `figures/`: Grafik hasil validasi dan perbandingan lokasi
- `report/`: Draf naskah format IMRaD
