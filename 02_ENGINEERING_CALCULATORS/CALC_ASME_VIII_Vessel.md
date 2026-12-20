---
id: "CALC-ASME8-001"
title: "Kalkulator Sizing Awal Bejana Tekan T-101"
category: "Engineering Calculator"
standard: "ASME BPVC Section VIII Div. 1 (UG-16, UG-27, UG-32, UG-99); ASME II-D"
target_files:
  - "CALC_ASME_VIII_Vessel.csv"
  - "inputs/T-101.yaml"
generated_by: "tools/calc/vessel.py (npm run calc)"
source_data:
  - "hmb_streams.json → S-103 (laju massa, densitas cair); geometri dan basis desain FDS-IC-DME-REA-001 Rev 1 §1.1 di inputs/T-101.yaml"
author: "Altaf Ramadhan Parvez (PIC)"
reviewer: "Rahul Ghulam Hidayatulloh (PM)"
status: "ACC Pembimbing"
review_evidence: "Sizing awal disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng.; diperiksa PM Rahul Ghulam Hidayatulloh (LOG-144, 20 Des 2026). Nilai berstatus ASUMSI tetap dikonfirmasi fabrikator pada PSTF 2."
google_ref: ""
last_updated: "2026-12-20"
tags: ["Vessel", "ASME VIII", "T-101", "Area-100"]
---

# Panduan Penggunaan: CALC_ASME_VIII_Vessel.csv

> 🔄 **FILE HASIL GENERATE (LOG-144).** CSV ditulis ulang oleh `npm run calc` dari `inputs/T-101.yaml` + `hmb_streams.json`. Jangan edit CSV; ubah input YAML.
>
> ⚠️ **Status data: ASUMSI.** Geometri (D 1,4 m, L 2,8 m), tekanan desain 19 barg, efisiensi sambungan, korosi dan suhu desain berasal dari basis FDS Rev 1 §1.1 dan `bab4_ekonomi.py` (LOG-105), belum dari fabrikator.

## 1. Cakupan
Memformalkan perhitungan T-101 (drum pencampur horizontal bertekanan, blanket N2) yang sebelumnya hanya ada di `bab4_ekonomi.py`: cek volume hold-up, tebal shell dan head menurut ASME VIII Div. 1, MAWP balik, tekanan uji hidrostatik dan massa. Nozzle (UG-37), sadel (metode Zick), MDMT (UCS-66) dan PWHT di luar cakupan dan dikaji fabrikator.

## 2. Persamaan
- Volume: $V = \frac{\pi}{4} D^2 L + 2 \cdot \frac{\pi D^3}{24}$ (head elipsoidal 2:1); $V_{req} = q_v \, t_{hold} / f_{level}$.
- Shell UG-27(c)(1): $t = \frac{P R}{S E - 0{,}6 P} + CA$, $R$ jari-jari dalam terkorosi; berlaku bila $P \le 0{,}385\,S E$.
- Head 2:1 UG-32(c): $t = \frac{P D}{2 S E - 0{,}2 P} + CA$, $D$ diameter dalam terkorosi.
- Tekanan hitung = tekanan desain + tekanan statik cairan penuh ($\rho g D$).
- MAWP balik dari tebal nominal − CA; uji hidrostatik UG-99(b) = 1,3 × MAWP (rasio tegangan = 1).

## 3. Input & Hasil (LOG-144)

| Input | Nilai | Status |
| :--- | ---: | :---: |
| Laju keluar S-103, densitas | 10.553,2 kg/h; 790,7 kg/m³ | HMB |
| Hold-up / level operasi | 10 menit / 50 % (minimum; volume terpasang memberi 11,3 menit, FDS Rev 1 §6.2) | ASUMSI (FDS Rev 1 §1.1) |
| D × L (T/T) | 1,4 m × 2,8 m | ASUMSI (FDS Rev 1 §1.1) |
| Tekanan / suhu desain | 19 barg / 65 °C | ASUMSI |
| Material, S | SA-516 Gr 70, 138 MPa | STANDAR (ASME II-D Tabel 1A) |
| E / CA / tebal nominal | 0,85 (RT spot) / 3 mm / 16 mm | ASUMSI |

| Hasil | Nilai | Cek |
| :--- | ---: | :---: |
| Volume dibutuhkan / tersedia | 4,45 / 5,03 m³ (hold-up aktual 11,3 menit) | PASS |
| Tekanan hitung | 1,911 MPa(g) (statik 0,011 MPa) | – |
| Tebal shell dibutuhkan (UG-27) | 11,57 + 3 = 14,57 mm | PASS (16 mm) |
| Tebal head 2:1 dibutuhkan (UG-32) | 11,47 + 3 = 14,47 mm | PASS (16 mm) |
| MAWP (puncak bejana) | 21,3 barg (shell menentukan) | PASS (≥ 19) |
| Tekanan uji hidrostatik | 27,7 barg | – |
| Massa kosong / operasi | ~2.110 kg (+10–15 % nozzle/sadel) / ~4.100 kg | – |

Hasil sama dengan basis FDS Rev 1 §1.1 (pelat 16 mm). Rasio L/D 2,0 berada di bawah kebiasaan drum horizontal (2–5); dapat dipertahankan karena volume dan tebal memenuhi, atau dioptimasi pada PSTF 2.

**Uji verifikasi (`npm run test:py`):** tebal shell UG-27, tebal head UG-32, MAWP balik dan volume dibandingkan hitung tangan untuk kasus D 1 m, P 1 MPa, S 138 MPa, E 1.

## 4. SOP
1. Ubah geometri atau basis desain hanya di `inputs/T-101.yaml`, lalu `npm run calc`.
2. Bila D/L berubah, perbarui juga `inputs/PSV-102.yaml` (luas basah kebakaran) dan biaya T-101 di `bab4_ekonomi.py`.
3. Konfirmasi S, E, CA dan toleransi forming head dengan fabrikator pada PSTF 2.

## 5. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 1.0 | 2026-12-20 | Claude Code (AI) | Kalkulator baru `tools/calc/vessel.py` (UG-27/UG-32/UG-99) untuk T-101, disetujui Dosen Pembimbing (status ACC Pembimbing); hasil konsisten dengan FDS Rev 0 §1.1 (LOG-144). |
| 1.1 | 2026-12-21 | Claude Code (Rakai) | Rujukan sumber input diperbarui ke FDS Rev 1 §1.1 dan P&ID Rev 1 (isi sama dengan Rev 0); hold-up terpasang 11,3 menit dicatat (FDS Rev 1 §6.2). Hasil tidak berubah (LOG-148). |
