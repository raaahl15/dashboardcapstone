---
id: "CALC-API520-001"
title: "Kalkulator Sizing Katup Pelepas Tekanan (PSV)"
category: "Engineering Calculator"
standard: "API 520 Part I / API 521 / API 526 / ASME BPVC Sec. VIII"
target_files:
  - "CALC_API520_PSV.csv"
  - "inputs/PSV-101.yaml"
  - "inputs/PSV-102.yaml"
generated_by: "tools/calc/psv.py, psv_vessel.py (npm run calc)"
source_data:
  - "hmb_streams.json → S-104 (W, T, MW, Z, k fase uap); set pressure & skenario di inputs/PSV-101.yaml"
  - "hmb_streams.json → S-103 (densitas cair PSV-102); laju overfill S-102 + S-114; sifat metanol NIST di inputs/PSV-102.yaml"
author: "Altaf Ramadhan Parvez (PIC)"
reviewer: "Rahul Ghulam Hidayatulloh (PM)"
status: "ACC Pembimbing"
review_evidence: "Sizing awal disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng.; diperiksa PM Rahul Ghulam Hidayatulloh (LOG-144, 20 Des 2026). PSV-101 dihitung ulang LOG-148 (disetujui PM/dosen) dengan set asumsi 16,1 barg dan tekanan balik flare 2,0 bar(a); set akhir tetap TBD-01 (PSTF 2)."
google_ref: ""
last_updated: "2026-12-21"
tags: ["Safety", "PSV", "Relief", "Area-100"]
---

# Panduan Penggunaan: CALC_API520_PSV.csv

> 🔄 **FILE HASIL GENERATE (LOG-020).** CSV ditulis ulang oleh `npm run calc` dari `inputs/PSV-101.yaml`, `inputs/PSV-102.yaml` + `hmb_streams.json`. Jangan edit CSV; ubah input YAML.
>
> ✅ **LOG-144 (2026-12-20): disetujui Dosen Pembimbing.** PSV-102 (T-101, set 19 barg) kini dihitung dengan dua skenario API 521 (overfill cair dan kebakaran); orifice **E** (126,5 mm²), status data ASUMSI. PSV-101 tidak berubah: tetap PLACEHOLDER karena set pressure R-101 = TBD-01 (lingkup PSTF 2 menurut FDS Rev 0).
>
> ✅ **LOG-148 (2026-12-21): PSV-101 dihitung ulang (keputusan PM, disetujui dosen).** Set 16,0 bar(g) "data contoh" diganti asumsi awal **16,1 barg**, yaitu set minimum agar alarm H PT-103 15,5 bar(a) (= 14,5 barg) tetap ≤ 90 % set (FDS Rev 1 §6.2). Tekanan balik diganti dari atmosfer ke **flare 2,0 bar(a)** (DBS Rev 2). Hasil: orifice tetap **K** (880,1 mm² → 1.185,8 mm², margin 35 %). Status data ASUMSI; set akhir = tekanan desain R-101 (TBD-01, PSTF 2).

## 1. Cakupan
Menentukan laju relief, luas orifice efektif (API 520 Part I), dan huruf orifice API 526 untuk PSV **Area 1**: saat ini **PSV-101** (proteksi R-101, fase uap). PSV-201/202 di CSV lama adalah lingkup Area 2/3 dan sudah dikeluarkan. Kajian skenario relief lengkap (API 521: kebakaran, kegagalan pendingin, runaway reaction) belum dikerjakan dan **wajib** sebelum hasil final.

## 2. Persamaan Luas Orifice (uap/gas, aliran kritis, API 520 Part I)
$$A = \frac{W}{C\, K_d\, P_1\, K_b\, K_c} \sqrt{\frac{T\, Z}{M}}$$

dengan $P_1 = P_{set}(1 + \text{overpressure}) + P_{atm}$; aliran kritis bila $P_2 < P_1 \left(\frac{2}{k+1}\right)^{k/(k-1)}$, selain itu dipakai persamaan subkritis.

## 3. Input & Hasil PSV-101 (LOG-020)

| Input | Nilai | Status |
| :--- | ---: | :---: |
| Skenario | Blocked outlet R-101: laju relief = laju masuk normal (S-104) | ASUMSI (API 521 §4.4.2) |
| $W$, $T$ | 10.553,2 kg/h; 250,0 °C | HMB (S-104) |
| $M$, $Z$, $k$ | 31,90 kg/kmol; 0,935; 1,215 | HMB (S-104 fase uap) |
| Set pressure | 16,1 bar(g) | ASUMSI (≥ 14,5 barg / 0,9; TBD-01) |
| Overpressure | 10 % | STANDAR (API 520, satu katup, non-kebakaran) |
| $K_d$ | 0,975 | STANDAR (sizing awal gas) |
| Tekanan balik, $K_b$, $K_c$ | 2,0 bar(a) (flare; 6 % set, konvensional); 1,0; 1,0 | ASUMSI |

| Hasil | Nilai |
| :--- | ---: |
| $P_1$ relief | 18,72 bar(a) |
| Rezim | kritis ($P_{cf}$ = 10,52 bar(a)) |
| Luas efektif $A$ | 880,1 mm² |
| Orifice API 526 | **K** (1.185,8 mm², margin 35 %) |

**Uji verifikasi:** API 520 Part I contoh 1 (kritis, 3.698 mm²) dan contoh 2 (subkritis, 4.248 mm²) direproduksi lewat modul `psv.py` utuh (termasuk penentuan rezim), selisih < 0,1 %.

## 3a. PSV-102 (T-101, LOG-144)

Modul `psv_vessel.py` menghitung dua skenario dan mengambil luas terbesar dari skenario yang kredibel:
1. **Overfill / blocked outlet cair**: LV-105 tertutup, umpan S-102 + S-114 tetap masuk pada 1,25 × normal. Kredibel karena tekanan shutoff P-101A/B (~21,4 bar(a), ASUMSI) di atas set + atm (20,0 bar(a)). Luas cair API 520 Part I ($K_d$ 0,65, overpressure 10 %, $K_w$ = $K_v$ = 1).
2. **Kebakaran eksternal** (API 521, drainase memadai, tanpa insulasi): $Q = 43\,200\,F\,A_w^{0,82}$ W; luas basah drum horizontal pada HLL 75 %; overpressure 21 %; suhu jenuh metanol dari korelasi Lee-Kesler dan kalor laten dari korelasi Watson (NIST: Tc 512,6 K, Pc 80,97 bar, ω 0,565, Tb 337,8 K, ΔHvap 35,21 kJ/mol).

| Input / hasil | Nilai | Status |
| :--- | ---: | :---: |
| Set pressure / tekanan balik | 19 barg / 2,0 bar(a) (flare) | ASUMSI (FDS Rev 1 §1.1) |
| Laju overfill | 13.195 kg/h (1,25 × (8.321,3 + 2.234,7)), ρ 790,7 kg/m³ | ASUMSI / HMB |
| Tekanan relief overfill | 21,91 bar(a) | – |
| Luas efektif overfill | 100,5 mm² | ASUMSI |
| Luas basah / kalor kebakaran | 9,80 m² / 280,8 kW | ASUMSI (D 1,4 m, L 2,8 m, HLL 75 %) |
| Tekanan relief / Tsat / kalor laten | 24,00 bar(a) / 173,5 °C / 758,6 kJ/kg | LITERATUR (korelasi) |
| Laju relief uap / luas efektif | 1.333 kg/h / 76,6 mm² | ASUMSI ($Z$ 0,85, $k$ 1,2) |
| **Skenario penentu / orifice** | **overfill cair → E (126,5 mm², margin 26 %)** | ASUMSI |

Skenario lain (kegagalan PIC-116 membuka N2 penuh, blow-by gas) dikaji di HAZOP PSTF 2. Suplai N2 diasumsikan 20 bar(a) (≈ set + atm) sehingga blow-by N2 tidak melampaui set.

**Uji verifikasi tambahan (LOG-144):** luas cair dibandingkan hitung tangan persamaan API 520 ($A = 11{,}78\,Q/K_d \sqrt{G/\Delta P}$), luas basah dan kalor API 521 dibandingkan hitung tangan, Lee-Kesler memberi titik didih normal metanol 337,8 K (selisih < 1 %).

## 4. Catatan atas CSV Lama (sudah diganti, Re-audit 2026-11-03)
1. **`PSV-101` undersized**: luas terhitung 845,2 mm², tetapi orifice terpilih huruf **J = 830 mm²** (lebih kecil dari kebutuhan). Orifice terpilih harus ≥ luas terhitung.
2. Laju relief (14.500 / 18.200 / 11.000 kg/h) tidak memiliki turunan skenario API 521 (blocked outlet, fire case, reflux failure, dll.).
3. Tag peralatan `REAC-01`, `C-01`, `C-02` belum mengikuti `tag_map.csv`.

## 5. SOP
1. Identifikasi seluruh skenario relief per peralatan berdasarkan API 521; pilih skenario dengan laju terbesar, lalu perbarui `relief_case` dan `W` di `inputs/PSV-101.yaml`.
2. Tetapkan set pressure dari tekanan desain R-101 (ganti asumsi 16,1 barg; jaga alarm H PT-103 ≤ 90 % set) dan tekanan balik dari data flare header.
3. Hitung manual luas orifice, pilih huruf orifice API 526 ≥ luas terhitung; tuliskan di laporan PSTF 2 Bab 2.
4. `npm run calc` sebagai verifikasi silang (library `fluids.safety_valve`); selisih < 0,5 %.

## 6. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Antigravity (AI) | Draf awal dari skrip bootstrap. |
| 0.2 | 2026-11-03 | Claude Code (AI) | Status → Draft; penandaan PLACEHOLDER; catatan PSV-101 undersized (LOG-004). |
| 1.0 | 2026-11-03 | Claude Code (AI) | Kalkulator skrip `tools/calc/psv.py`; PSV-101 dari HMB S-104 → orifice K; PSV Area 2/3 dikeluarkan; uji API 520 (LOG-020). |
| 2.0 | 2026-12-20 | Claude Code (AI) | Disetujui Dosen Pembimbing (status ACC Pembimbing). PSV-102 (T-101) ditambahkan lewat `psv_vessel.py`: overfill cair + kebakaran API 521 (Lee-Kesler/Watson), orifice E. PSV-101 tetap PLACEHOLDER (TBD-01, PSTF 2) (LOG-144). |
| 2.1 | 2026-12-21 | Claude Code (Rakai) | PSV-101 dihitung ulang (LOG-148, keputusan PM/dosen): set 16,1 barg ASUMSI (syarat alarm H PT-103), tekanan balik flare 2,0 bar(a); orifice tetap K, luas 880,1 mm². |
