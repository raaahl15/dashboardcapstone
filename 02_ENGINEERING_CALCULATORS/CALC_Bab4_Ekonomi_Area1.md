---
id: "CALC-BAB4-EKONOMI-001"
title: "Model Bab 4 Kajian Tekno-Ekonomi Area 1 (CAPEX/OPEX I&C + kelayakan berbasis penjualan produk)"
category: "Financial & Economic Evaluation"
standard: "AACE International RP 18R-97 (klasifikasi estimasi); Towler & Sinnott ed. 2 (korelasi biaya alat); Peters, Timmerhaus & West (faktor Lang)"
target_files:
  - "CALC_Bab4_Ekonomi_Area1.csv"
generated_by: "tools/calc/bab4_ekonomi.py (.venv/Scripts/python -I tools/calc/bab4_ekonomi.py)"
source_data:
  - "04_INSTRUMENTATION_ISA20/Master_Instrument_Index_DME.csv (Rev D, 57 tag, 29 I/O; LOG-103)"
  - "01_PROCESS_SIMULATION_DWSIM/exported_data/hmb_streams.json (S-01, S-08, beban HEAT-01/COOL-01/RC-01)"
  - "Harga & parameter publik (BI, JISDOR, S&P Global Platts, IMARC, Nexizo, Transcat, Chemical Processing) - dicatat per baris INPUT/BASIS di CSV"
author: "Heidi Falina Brilian (PIC WO-027); model disusun Claude Code (AI) atas instruksi PM (LOG-083)"
reviewer: ""
status: "Draft"
review_evidence: ""
google_ref: "https://docs.google.com/document/d/1sR0IRYj7mvfL_qnL9qyKI035ig14XihuafEGQR_c62w/edit?tab=t.33xr9zr6esko"
last_updated: "2026-12-13"
tags: ["Bab 4", "CAPEX", "OPEX", "I&C", "NPV", "IRR", "Sensitivitas", "WO-027"]
---

# Panduan: CALC_Bab4_Ekonomi_Area1.csv

> 🔄 **FILE HASIL GENERATE.** CSV ditulis ulang oleh `tools/calc/bab4_ekonomi.py`. Jangan edit CSV; ubah blok `IN`/`UP` di skrip lalu jalankan ulang. Kasus dasar diverifikasi silang dengan `inputs/NPV-001.yaml` (`npm run calc`, mesin `npv.py`).
>
> ⚠️ **STATUS ASUMSI.** Harga instrumen sebagian dari harga distributor 2026, sebagian asumsi (ditandai di kolom STATUS). Ketelitian setara AACE Class 3–4; RFP menargetkan Class 2 (penawaran vendor di DED).

## 1. Struktur (keputusan PM 2026-11-12: "dua lapis")
| Lapis | Isi | Dasar |
| :--- | :--- | :--- |
| 1 | CAPEX & OPEX I&C, bottom-up dari Instrument Index Rev C | RFP §3.3.1 |
| 2 | Kelayakan Area 1: α × (penjualan DME − biaya metanol) − OPEX Area 1, terhadap CAPEX Area 1 (faktorial peralatan + I&C) | Arahan Bimbingan 6 (basis penjualan produk, per area dulu) |

## 2. Section CSV
`INPUT` (nilai, sumber, status) · `CAPEX_IC` · `OPEX_IC` · `CAPEX_A1` · `PRODUKSI` · `EKONOMI_BASE` · `SENS_RATE` / `SENS_DME` / `SENS_MEOH` / `SENS_ALPHA` · `SKENARIO` (harga Q3 2026) · `IMPAS`.

## 3. Hasil kasus dasar (Rev E, 2026-12-13, LOG-105; nilai Rev D LOG-103 dalam kurung)
| Besaran | Nilai |
| :--- | ---: |
| CAPEX I&C | 643.092 USD (Rp 11,61 miliar) (tetap) |
| OPEX I&C | 48.499 USD/tahun (tetap) |
| CAPEX Area 1 | 2.057.789 USD (2.032.192) |
| OPEX Area 1 | 1.305.920 USD/tahun (1.304.620) |
| Arus kas bersih Area 1 (α = 1/3) | 391.274 USD/tahun (392.574) |
| NPV (i = 10 %, 20 tahun) / IRR / PBP | 1.273.344 USD / 18,4 % / 5,3 tahun (1.310.008 / 18,7 % / 5,2) |
| Harga DME untuk NPV = 0 | 550,5 USD/t, dasar 560 (550,2) |
| Skenario harga Q3 2026 (DME 570, metanol 480) | NPV −27,6 juta USD (−27,6) |

Perubahan Rev D (P&ID Rev D disetujui PM 13 Des 2026): T-101 bejana tekan desain 17 barg (D 1,4 m × L 2,8 m, t 14 mm, ±2.000 kg; sebelumnya drum atmosferik ±1.500 kg), P-101A/B 2 unit, + PT-116, PV-116A/B, PI-108A/B, HS/YL-115A/B (I/O), LV-105 pindah ke kelompok ≤ 2" (line 2" S-103, Kv 14,8; FV-101 Kv 11,7). Payback 5,2 tahun dilaporkan sebagai informasi (RFP dan Panduan tidak menetapkan batas); naik dari 4,7 tahun pada Rev C karena P-101B dan T-101 bejana tekan 17 barg.

Perubahan Rev E (basis sizing instrumen FDS-IC-DME-2026-001 §1.1, disetujui PM 13 Des 2026, LOG-105): T-101 desain 19 barg (UG-27: t = 11,4 mm + CA 3 mm → pelat 16 mm, dulu 14 mm; massa ±2.300 kg, dulu ±2.000 kg), motor P-101A/B 6,6 kW (dP pompa ±17,0 bar; DWSIM 5,65 kW / 14,5 bar). Item I&C tidak berubah (tag dan jumlah I/O sama). Payback sederhana 5,18 → 5,26 tahun (dibulatkan 5,3; terdiskonto 7,66 → 7,84 tahun), tetap dilaporkan sebagai informasi.

Kesimpulan: **layak bersyarat**; risiko dominan adalah selisih harga DME–metanol, bukan suku bunga atau biaya I&C.

## 4. Yang perlu ditindaklanjuti
- α (porsi Area 1) disepakati dengan Area 2/3 berdasarkan CAPEX masing-masing.
- Harga DCS, logic solver SIS, katup kendali, dan ESDV diganti penawaran vendor (target AACE Class 2).
- CEPCI 2025 (nilai absolut berbayar) menggantikan CEPCI 2023 = 797,9.

## 5. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-12 | Claude Code (AI) | Model dua lapis Bab 4 dibuat; harga dari riset web dengan sitasi; diisi ke Laporan PSTF 1 Bab 4 (Tabel 4.1–4.7) (LOG-083). |
| 0.2 | 2026-12-13 | Claude Code (AI) | Rev D: Index 57 tag/29 I/O, T-101 bejana tekan 17 barg, P-101A/B 2 unit, katup/transmitter baru; Laporan Bab 4 Tabel 4.1–4.7 diperbarui (LOG-103). |
| 0.3 | 2026-12-13 | Claude Code (AI) | Rev E (FDS §1.1): T-101 19 barg pelat 16 mm, motor P-101 6,6 kW; CAPEX Area 1 2.057.789 USD, NPV 1.273.344 USD, IRR 18,4 %, PBP 5,26 tahun (LOG-105). Laporan Drive tidak diubah. |
