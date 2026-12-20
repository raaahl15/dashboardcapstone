---
id: "CALC-ISO5167-001"
title: "Kalkulator Sizing Orifice Plate Flowmeter"
category: "Engineering Calculator"
standard: "ISO 5167-1 / ISO 5167-2 (atau AGA Report No. 3)"
target_files:
  - "CALC_ISO5167_Orifice.csv"
  - "inputs/FE-101.yaml"
generated_by: "tools/calc/orifice.py (npm run calc)"
source_data:
  - "hmb_streams.json → S-102 (q_m, P, T, rho, mu fase cair); input lain di inputs/FE-101.yaml"
author: "Altaf Ramadhan Parvez (PIC)"
reviewer: "Rahul Ghulam Hidayatulloh (PM)"
status: "ACC Pembimbing"
review_evidence: "Sizing awal disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng.; diperiksa PM Rahul Ghulam Hidayatulloh (LOG-144, 20 Des 2026). Nilai berstatus ASUMSI/PLACEHOLDER tetap ditandai dan dikonfirmasi pada PSTF 2."
google_ref: ""
last_updated: "2026-12-20"
tags: ["Flow", "Orifice", "Area-100", "Instrumentation"]
---

# Panduan Penggunaan: CALC_ISO5167_Orifice.csv

> ✅ **LOG-144 (2026-12-20): sizing FE-101 final, disetujui Dosen Pembimbing.** Hasil tidak berubah dari LOG-105: β 0,587, d 30,82 mm, range 0–25 kPa = 0–11.000 kg/h, ΔP normal 14,3 kPa, rugi permanen 9,1 kPa. Status data tetap ASUMSI (ΔP desain, tapping, faktor laju). Rujukan line kini P&ID PID-IC-DME-REA-001 Rev 0.
>
> 🔄 **FILE HASIL GENERATE (LOG-020).** CSV ditulis ulang oleh `npm run calc` dari `inputs/FE-101.yaml` + `hmb_streams.json`. Jangan edit CSV; ubah input YAML.
>
> ⚠️ **Status data: ASUMSI.** Diameter pipa dari line sizing S-102 (2" Sch 40, line 2"-ME-10-1002-A1A-NI). ΔP desain, tapping, faktor laju maksimum, dan range transmitter masih ASUMSI. Hasil belum boleh dikutip ke laporan sebelum dikonfirmasi PIC.
>
> 🔁 **LOG-102 (2026-12-13, keputusan PM opsi B):** basis kembali ke **S-102** (umpan segar 8.321,3 kg/h, discharge P-101A/B sebelum T-101). Alasannya:
> - PFD/P&ID Rev D: T-101 kini drum pencampur bertekanan *setelah* pompa.
> - RFP §2.1: "FC pada pompa umpan PUMP-01".
> - DWSIM hanya menetapkan S-01 (261,65 kmol/h).
>
> LOG-098 (basis S-103, 10.553,2 kg/h; β 0,577; range 0–14.000 kg/h) tidak berlaku lagi.
>
> 🔁 **LOG-105 (2026-12-13, basis sizing disetujui PM, FDS-IC-DME-REA-001 §1.1):** ΔP desain 25 kPa kini pada **skala penuh 11.000 kg/h** (dulu pada laju normal), faktor laju min. 0,5. Hasil: β 0,518 → **0,587**, d 27,21 → **30,82 mm**, range 0–43,8 → **0–25 kPa**, ΔP normal 25,0 → **14,3 kPa**, rugi permanen 17,8 → **9,1 kPa**.

## 1. Tujuan & Ruang Lingkup
Menghitung diameter bore orifice ($d$), rasio diameter ($\beta = d/D$), koefisien debit ($C$), faktor ekspansi ($\varepsilon$), dan rugi tekanan permanen untuk **FE-101** (loop FIC-101), yaitu pengukuran laju umpan metanol segar **cair** di discharge pompa P-101A/B sebelum T-101 (aliran **S-102**, line 2"-ME-10-1002-A1A-NI; transmitter FT-101). Sejak LOG-098 juga dihitung ΔP pada laju maksimum dan pada batas atas range FT-101, dengan bore tetap. CSV lama memakai uap 250 °C di S-01, padahal FIC-101 menurut index berada di discharge pompa (cair); hal ini sudah dikoreksi.

## 2. Standar Acuan
- **ISO 5167-1** — prinsip umum pengukuran aliran dengan alat beda tekanan.
- **ISO 5167-2** — orifice plate: persamaan Reader-Harris/Gallagher untuk $C$, persamaan $\varepsilon$, batas keberlakuan.
- Panduan Capstone DTNTF 2026 BAB IV §4.1: sizing orifice **wajib dihitung secara numerik dan manual**.

## 3. Parameter Input

| Variabel | Simbol | Nilai | Sumber | Status |
| :--- | :---: | ---: | :--- | :---: |
| Laju alir massa normal | $q_m$ | 8.321,3 kg/h | `hmb_streams.json` → S-102 | HMB |
| Tekanan hulu | $P_1$ | 15,50 bar(a) | `hmb_streams.json` → S-102 | HMB |
| Suhu hulu | $T_1$ | 25,3 °C | `hmb_streams.json` → S-102 | HMB |
| Densitas cair | $\rho_1$ | 791,7 kg/m³ | `hmb_streams.json` → S-102 (NRTL) | HMB |
| Viskositas cair | $\mu$ | 0,551 cP | `hmb_streams.json` → S-102 | HMB |
| Diameter dalam pipa | $D$ | 52,51 mm | CALC_LineSizing S-102 → 2" Sch 40 (ASME B36.10M) | ASUMSI |
| ΔP desain pada skala penuh ($q_{m,FS}$) | $\Delta p$ | 25 kPa | FDS §1.1 (PM 13-12-26): konvensi rentang DP 0–100 inH₂O; β 0,2–0,7 | ASUMSI |
| Jenis tapping | – | flange | ISO 5167-2 §5.2.1; konfirmasi spesifikasi | ASUMSI |
| Faktor laju maks. / min. | – | 1,25 / 0,5 × normal | FDS §1.1 (keputusan proyek) | ASUMSI |
| Batas atas range FT-101/FIC-101 | $q_{m,FS}$ | 11.000 kg/h | LOG-102; FDS §1.1 (normal 70–80 % span, maks. ≤ 95 %) | ASUMSI |

Untuk cairan $\varepsilon = 1$; eksponen isentropik tidak dipakai.

## 4. Persamaan (ISO 5167-2)
$$q_m = \frac{C}{\sqrt{1 - \beta^4}}\, \varepsilon\, \frac{\pi}{4} d^2 \sqrt{2\, \Delta p\, \rho_1}$$

Batas keberlakuan orifice (flange/corner/D–D/2 tappings): $0{,}1 \le \beta \le 0{,}75$, $d \ge 12{,}5$ mm, $50 \le D \le 1000$ mm, dan batas $Re_D$ minimum sesuai jenis tapping.

## 5. Hasil Skrip (verifikasi silang, LOG-105: S-102, D = 52,51 mm, ΔP 25 kPa pada 11.000 kg/h)

| Hasil | Nilai | Cek ISO 5167-2 §5.3.1 |
| :--- | ---: | :--- |
| Diameter bore $d$ | 30,82 mm | ≥ 12,5 mm ✅ |
| $\beta$ | 0,587 | 0,10–0,75 ✅ (FDS §1.1: 0,2–0,7) |
| $C$ (Reader-Harris/Gallagher, laju normal) | 0,6118 | – |
| $Re_D$ | 101.784 | ≥ max(5000; 170 β² D) ✅ |
| Kecepatan di pipa | 1,35 m/s | – |
| ΔP pada laju normal | 14,3 kPa | – |
| Rugi tekanan permanen (laju normal) | 9,1 kPa | – |

**Range transmitter (bore tetap; $C$ dihitung ulang pada tiap laju):**

| Titik | Laju | % span (0–11.000 kg/h) | ΔP |
| :--- | ---: | ---: | ---: |
| Minimum (0,5 × normal) | 4.160,6 kg/h | 37,8 % | 3,5 kPa |
| Normal (HMB S-102) | 8.321,3 kg/h | 75,6 % | 14,3 kPa |
| Maksimum (1,25 × normal) | 10.401,6 kg/h | 94,6 % | 22,3 kPa |
| Batas atas range | 11.000 kg/h | 100 % | 25,0 kPa |

Range ΔP FE-101/FT-101 dikalibrasi **0–25 kPa ≙ 0–11.000 kg/h** (ekstraksi akar di FT/DCS; LOG-105). Nilai LOG-102 (β 0,518, d 27,21 mm, 0–43,8 kPa) dan LOG-098 (S-103: β 0,577, d 30,28 mm, 0–44,1 kPa ≙ 0–14.000 kg/h) diganti.

**Temuan (LOG-020) ditindaklanjuti di LOG-036:** pipa 6" terlalu besar (0,16 m/s, β 0,18). Line sizing menetapkan 2" Sch 40 (1,35 m/s), sehingga β = 0,52 (LOG-036) dan kini 0,587 (LOG-105), di dalam rentang yang disarankan.

**Uji verifikasi** (`tools/calc/test_verification.py`): $C$ dari skrip dibandingkan dengan implementasi **independen** persamaan (4) ISO 5167-2 yang ditulis langsung dari standar (3 kasus, selisih < 10⁻⁵), dan laju alir dihitung balik dengan persamaan dasar ISO 5167-1 (selisih < 10⁻⁴). Kasus β < 0,10 terbukti ditolak (FAIL).

## 6. Catatan atas CSV Lama (sudah diganti, Re-audit 2026-11-03)
1. Dari input CSV ($d$ = 85,2 mm; $\beta$ = 0,553; $\Delta p$ = 25 kPa; $\rho_1$ = 11,24 kg/m³; $C$ = 0,6012; $\varepsilon$ = 0,985), persamaan di §4 menghasilkan $q_m \approx$ **9.600 kg/h**, bukan 12.500 kg/h.
2. Dari $q_m$ = 12.500 kg/h, $D$ = 154,08 mm, $\mu$ = 0,0165 cP diperoleh $Re_D = 4 q_m / (\pi D \mu) \approx$ **1,7 × 10⁶**, bukan 385.400.
3. Sumber densitas tertulis "DWSIM Peng-Robinson", padahal model simulasi memakai NRTL.
4. Tag `REAC-01` tidak sesuai tag DWSIM (`RC-01`); tag pabrik final mengikuti `tag_map.csv`.

## 7. SOP
1. Pastikan `hmb_streams.json` terbaru (`npm run sync:dwsim`, cek `meta.extracted_at`).
2. Perbarui `inputs/FE-101.yaml` (ganti nilai PLACEHOLDER/ASUMSI dengan sumber yang sah).
3. Hitung manual sesuai §4 (iterasi $C$ ↔ $Re_D$) dan tuliskan langkahnya di laporan PSTF 2 Bab 2.
4. `npm run calc` sebagai **pemeriksa silang**; selisih manual vs skrip harus < 0,5 %. `npm run test:py` harus lulus.
5. Bila semua input berstatus HMB/STANDAR/LITERATUR (atau ASUMSI yang disetujui PIC), ajukan `Review Internal`.

## 8. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Antigravity (AI) | Draf awal dari skrip bootstrap. |
| 0.2 | 2026-11-03 | Claude Code (AI) | Status → Draft; penandaan PLACEHOLDER; catatan inkonsistensi (LOG-004). |
| 1.0 | 2026-11-03 | Claude Code (AI) | Kalkulator skrip `tools/calc/orifice.py`; FE-101 di S-102 (cair); CSV generate; uji verifikasi (LOG-020). |
| 1.1 | 2026-11-04 | Claude Code (AI) | D = 52,51 mm dari line sizing (2" Sch 40); β 0,518; status data PLACEHOLDER → ASUMSI (LOG-036). |
| 1.2 | 2026-12-13 | Claude Code (AI) | Basis S-102 → S-103 (10.553,2 kg/h, PFD Rev C); β 0,577, d 30,28 mm; ΔP pada laju maks dan range 0–14.000 kg/h ≙ 0–44,1 kPa (LOG-098). |
| 1.3 | 2026-12-13 | Claude Code (AI) | Rev D opsi B (PM): basis kembali ke S-102 (8.321,3 kg/h, line 1002); β 0,518, d 27,21 mm; range 0–11.000 kg/h ≙ 0–43,8 kPa (LOG-102). |
| 1.4 | 2026-12-13 | Claude Code (AI) | Basis sizing FDS §1.1 (PM): ΔP 25 kPa pada skala penuh 11.000 kg/h (input `dP_basis: full_scale`), faktor min. 0,5; β 0,587, d 30,82 mm, range 0–25 kPa, ΔP normal 14,3 kPa, rugi permanen 9,1 kPa (LOG-105). |
| 2.0 | 2026-12-20 | Claude Code (AI) | Sizing awal final disetujui Dosen Pembimbing (status ACC Pembimbing); angka tidak berubah; rujukan P&ID Rev D → Rev 0 di input (LOG-144). |
