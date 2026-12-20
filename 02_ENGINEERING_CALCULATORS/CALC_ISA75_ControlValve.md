---
id: "CALC-ISA75-001"
title: "Kalkulator Sizing Katup Kendali (Control Valves)"
category: "Engineering Calculator"
standard: "ANSI/ISA-75.01.01 / IEC 60534-2-1; FDS-IC-DME-REA-001 Rev 1 §1.1"
target_files:
  - "CALC_ISA75_ControlValve.csv"
  - "inputs/FV-101.yaml"
  - "inputs/LV-105.yaml"
  - "inputs/TV-104.yaml"
  - "inputs/TV-109.yaml"
  - "inputs/LV-113.yaml"
  - "inputs/PV-111.yaml"
  - "inputs/PV-116A.yaml"
  - "inputs/PV-116B.yaml"
  - "inputs/PV-103.yaml"
generated_by: "tools/calc/control_valve.py, control_valve_gas.py, control_valve_2ph.py, valve_common.py (npm run calc)"
source_data:
  - "hmb_streams.json → S-102 (FV-101), S-103 (LV-105), S-107 (PV-103); utilitas (minyak panas, CW, BFW/kukus, N2) dari neraca energi HMB + ASUMSI di inputs/*.yaml"
author: "Altaf Ramadhan Parvez (PIC)"
reviewer: "Rahul Ghulam Hidayatulloh (PM)"
status: "ACC Pembimbing"
review_evidence: "Sizing awal disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng.; diperiksa PM Rahul Ghulam Hidayatulloh (LOG-144, 20 Des 2026). Nilai berstatus ASUMSI tetap wajib dikonfirmasi data vendor PSTF 2."
google_ref: ""
last_updated: "2026-12-20"
tags: ["Control Valve", "Cv", "Area-100", "Instrumentation"]
---

# Panduan Penggunaan: CALC_ISA75_ControlValve.csv

> 🔄 **FILE HASIL GENERATE.** CSV ditulis ulang oleh `npm run calc` dari `inputs/*.yaml` (kalkulator `control_valve_liquid`, `control_valve_gas`, `control_valve_two_phase`) + `hmb_streams.json`. Jangan edit CSV; ubah input YAML.
>
> ✅ **LOG-144 (2026-12-20): sizing awal final, disetujui Dosen Pembimbing.** Seluruh 9 katup kendali Area 1 kini dihitung (sebelumnya hanya FV-101 dan LV-105). Ukuran badan dipilih otomatis dengan aturan FDS Rev 0 §1.1 (Cv rated ≥ 1,2 × Cv maks., bukaan 20–80 % antara laju min. dan maks.).
>
> ⚠️ **Status data: ASUMSI.** Data utilitas (minyak panas, air pendingin, BFW/kukus, N2) belum ada di model DWSIM; laju diturunkan dari beban termal HMB, sifat fluida dari literatur, dan tekanan header diasumsikan. Cv rated memakai aturan praktis (globe 12 × NPS², butterfly 25 × NPS²) dan FL/Fd/xT tipikal IEC 60534-2-1 Lampiran A. Semua wajib diganti data vendor pada PSTF 2.

## 1. Cakupan
Menghitung $K_v$/$C_v$ pada laju normal, maksimum (1,25 ×) dan minimum (0,5 ×), memeriksa choked flow, laminar dan flashing, lalu memilih ukuran badan katup awal untuk 9 katup kendali Area 1 di P&ID PID-IC-DME-REA-001 Rev 0:
- **Cair:** FV-101 (S-102), LV-105 (S-103), TV-104 (minyak panas balik E-101), TV-109 (CW balik E-102, butterfly), LV-113 (BFW ke R-101).
- **Gas/uap:** PV-111 (kukus jenuh R-101 ke header MP), PV-116A (N2 blanket T-101), PV-116B (vent T-101 ke flare, choked diizinkan).
- **Dua fase:** PV-103 (efluen S-107), metode jumlah $K_v$ (fase cair jenuh dihitung flashing + fase uap persamaan gas IEC), konservatif.

## 2. Standar Acuan
- **ISA-75.01.01 / IEC 60534-2-1**: persamaan aliran cair dan gas.
- **FDS-IC-DME-REA-001 Rev 1 §1.1** (disetujui; aturan sama dengan Rev 0): faktor laju 1,25/0,5; ΔP normal ≥ 0,7 bar dan ≥ 20 % ΔP sistem; bukaan 20–80 %; Cv terpasang ≥ 1,2 × Cv maks.
- Panduan Capstone DTNTF 2026 BAB IV §4.1: nilai $C_v$ serta analisis pencegahan kavitasi wajib dihitung.

## 3. Persamaan Utama
- Cair (turbulen, non-choked): $C_v = \frac{Q}{N_1 F_P} \sqrt{\frac{\rho_1/\rho_0}{\Delta p}}$; choked bila $\Delta p \ge F_L^2 (p_1 - F_F p_v)$.
- Gas: $C_v = \frac{W}{N_6 F_P Y \sqrt{x p_1 \rho_1}}$, $Y = 1 - \frac{x}{3 F_\gamma x_T}$; choked bila $x \ge F_\gamma x_T$ ($F_\gamma = k/1{,}40$).
- Bukaan equal percentage: $x = 1 + \ln(C_v/C_{v,r}) / \ln R$, dengan $R = 50$.

## 4. Hasil (LOG-144)

| Tag | Layanan | Basis laju normal | $K_v$ normal / maks / min (m³/h) | $C_v$ maks | Badan awal | $C_{v,r}$ | Bukaan min–normal–maks |
| :--- | :--- | :--- | ---: | ---: | :---: | ---: | :---: |
| FV-101 | Umpan metanol S-102 | 8.321,3 kg/h (HMB) | 9,36 / 12,57 / 4,30 | 14,5 | 2" | 48 | 42–62–69 % |
| LV-105 | Keluaran T-101 S-103 | 10.553,2 kg/h (HMB) | 11,87 / 22,93 / 4,45 | 26,5 | **3"** (line 2") | 108 | 22–47–64 % |
| TV-104 | Minyak panas balik E-101 | 70.890 kg/h (4.726 kW / cp 2,4 / ΔT 100 K) | 76,9 / 96,2 / 38,5 | 111,2 | **6"** (line 4") | 432 | 42–60–65 % |
| TV-109 | CW balik E-102 (butterfly) | 279.540 kg/h (3.246 kW / 4,18 / ΔT 10 K) | 335,6 / 419,5 / 167,8 | 484,9 | 8" | 1.600 | 46–64–69 % |
| LV-113 | BFW 105 °C ke R-101 | 1.119 kg/h (733 kW / 2.358 kJ/kg) | 0,81 / 1,01 / 0,41 | 1,2 | 1" trim 40 % | 4,8 | 41–58–64 % |
| PV-111 | Kukus 21 → 15 bar(a) | 1.119 kg/h | 5,23 / 6,54 / 2,62 | 7,6 | 1-1/2" (line 2") | 27 | 44–62–67 % |
| PV-116A | N2 20 → 16,7 bar(a) | 252 kg/h (perpindahan 13,35 m³/h) | 1,00 / 1,25 / 0,50 | 1,4 | 1" | 12 | 22–40–46 % |
| PV-116B | Vent 16,7 → 2,0 bar(a), choked | 252 kg/h | 0,79 / 0,99 / 0,40 | 1,1 | 1" trim 40 % | 4,8 | 40–58–63 % |
| PV-103 | Efluen dua fase 14,2 → 10,4 bar(a) | 10.553,2 kg/h, x uap 0,096 (HMB S-107) | 12,42 / 15,53 / 6,21 | 17,9 | 2" (line 3") | 48 | 51–69–75 % |

Status data semua baris: ASUMSI. Semua kasus cair tidak choked, tidak laminar, tidak flashing (TV-109 dan LV-113 diperiksa dengan $p_v$ air pada 40/105 °C). PV-111 dan PV-116A tidak choked; PV-116B choked (diizinkan, kebisingan dicek vendor). PV-103: fase cair dianggap jenuh sehingga flashing; trim anti-erosi atau outlet diperbesar dikaji vendor.

**Temuan untuk PSTF 2:**
1. **LV-105**: badan 2" membuka ~85 % pada laju maks. (ΔP maks. hanya 0,42 bar), sehingga dipilih 3" pada line 2". Opsi: perbesar line S-103 ke 3" atau naikkan ΔP katup; konfirmasi dengan Cv vendor.
2. **TV-104**: dengan ΔP 1,0 bar dan Cv rated 12 × NPS², badan 4" membuka ~86 % pada laju maks., sehingga terpilih 6" pada line 4". Opsi: ΔP 1,5 bar atau Cv vendor 4" yang lebih besar; bergantung pada pemilihan fluida minyak panas.
3. **TV-109** 8" butterfly sama dengan EST Rev 0 (CV_L 8").
4. Badan lebih kecil dari line (PV-103, PV-111) memakai reducer; $K_v$ dihitung pada $F_P$ = 1, hitung ulang setelah ukuran vendor final.

**Uji verifikasi (`npm run test:py`, 52 lulus):** IEC 60534-2-1 contoh 1 dan 2 (cair) serta contoh 3 (gas) lewat modul `control_valve_gas`, termasuk konversi laju massa ke m³/s normal; persamaan Antoine pada titik didih normal metanol; rumus bukaan equal percentage; logika seleksi badan (LV-105: 2" ditolak, 3" dipilih).

## 5. Catatan atas CSV Lama (sudah diganti, Re-audit 2026-11-03)
1. `TCV-102` menulis `450 kg/h` di kolom `FLOW_M3_H` (satuan tidak konsisten).
2. Belum ada kolom $p_v$, $F_L$, $F_F$, sehingga pemeriksaan kavitasi yang diwajibkan panduan belum ada.
3. Kolom gas (`PCV-201`) memakai format kolom yang sama dengan cair; persamaan gas membutuhkan $M$, $Z$, $\kappa$, $x_T$.

## 6. SOP
1. Kondisi proses diambil otomatis dari `hmb_streams.json` (rujukan stream di YAML memakai tag pabrik); data utilitas ditulis sebagai ASUMSI dengan sumber.
2. Hitung manual $C_v$ pada laju min/normal/maks + cek kavitasi; tuliskan di laporan PSTF 2 Bab 2.
3. `npm run calc` sebagai verifikasi silang (library `fluids`, IEC 60534-2-1); selisih < 0,5 %.
4. Setelah data vendor ada, ganti `cv_per_in2`, `FL`, `Fd`, `xT` dan `d_valve`, lalu jalankan ulang; bukaan harus tetap 20–80 %.

## 7. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Antigravity (AI) | Draf awal dari skrip bootstrap. |
| 0.2 | 2026-11-03 | Claude Code (AI) | Status → Draft; penandaan PLACEHOLDER; catatan inkonsistensi (LOG-004). |
| 1.0 | 2026-11-03 | Claude Code (AI) | Kalkulator skrip `tools/calc/control_valve.py`; FCV-101 dari HMB; tag Area 2/3 dikeluarkan; uji IEC (LOG-020). |
| 1.1 | 2026-11-04 | Claude Code (AI) | Tag FCV-101 → FV-101 (P&ID); D = 52,51 mm dari line sizing (2" Sch 40); Kv tidak berubah (Fp = 1); status data PLACEHOLDER → ASUMSI (LOG-036). |
| 1.2 | 2026-12-13 | Claude Code (AI) | Basis S-102 → S-103 (10.553,2 kg/h, PFD Rev C); Kv 11,87 normal / 14,84 maks (faktor 1,25 tetap) (LOG-098). |
| 1.3 | 2026-12-13 | Claude Code (AI) | Rev D opsi B (PM): FV-101 kembali ke S-102 (Kv 9,36/11,70); LV-105 baru di S-103 (Kv 11,87/14,84) (LOG-102). |
| 1.4 | 2026-12-13 | Claude Code (AI) | Basis sizing FDS §1.1 (PM): kasus minimum (0,5 × normal) ditambahkan, ΔP per kasus (`dP_max`/`dP_min`), P1 LV-105 16,73 bar(a); Kv FV-101 9,36/12,57/4,30, LV-105 11,87/22,93/4,45 (LOG-105). |
| 2.0 | 2026-12-20 | Claude Code (AI) | Sizing awal final disetujui Dosen Pembimbing (status ACC Pembimbing). Kalkulator gas (`control_valve_gas.py`), dua fase (`control_valve_2ph.py`) dan seleksi badan FDS §1.1 (`valve_common.py`) ditambahkan; input `Pv` langsung untuk utilitas. TV-104, TV-109, LV-113, PV-111, PV-116A/B dan PV-103 dihitung (sebelumnya TBD PSTF 2). Temuan LV-105 3" dan TV-104 6" dicatat. Rujukan P&ID Rev D → Rev 0 (LOG-144). |
