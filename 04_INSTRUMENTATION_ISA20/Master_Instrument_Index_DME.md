---
id: "IDX-IC-DME-REA-001"
title: "Master Instrument Index & I/O List Pabrik DME Area 1"
category: "Instrumentation Database"
standard: "ISA-5.1 / ISA-TR20.00.01 / API RP 554 (I/O List)"
target_files:
  - "Master_Instrument_Index_DME.csv"
generated_by: "tools/sync/pull_sheets.js (npm run pull:sheets -- --key instrument_index --from-file <csv>)"
source_data:
  - "Google Sheets (registry key: instrument_index); 59 tag selaras P&ID PID-IC-DME-REA-001 Rev 1 (IFC), FDS-IC-DME-REA-001 Rev 1, URS-IC-DME-REA-001 Rev 2, Alarm DB Rev 0, HMB DWSIM; CSV = snapshot read-only"
author: "Jonathan Pangihutan Michael Siahaan (PIC)"
reviewer: "Altaf Ramadhan Parvez"
status: "ACC Pembimbing"
review_evidence: "Disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng.; diperiksa PM Rahul Ghulam Hidayatulloh (LOG-143, 20 Des 2026); Rev 1 sizing awal disetujui Dosen Pembimbing (LOG-144, 20 Des 2026); Rev 2 rujukan final setelah audit LOG-147, keputusan revisi disetujui (LOG-148, 21 Des 2026)"
google_ref: "https://docs.google.com/spreadsheets/d/1-BvV9mhCch-APvT72VyMZlRTp4wXACQ_lQA2tuYV5kM/edit"
last_updated: "2026-12-21"
tags: ["Instrument Index", "IO List", "ISA-5.1"]
---

# Panduan Penggunaan: Master_Instrument_Index_DME.csv

> ✅ **2026-12-21 (LOG-148): IDX-IC-DME-REA-001 Rev 2 (IFU)**, rujukan final setelah audit lintas dokumen LOG-147. Jumlah tag dan I/O tetap (59 tag; AI 14, AO 9, DI 3, DO 3 = 29 I/O fisik; Soft 22; Mechanical 8).
> - Kolom `SETPOINT_ALARM` (21 baris) kini merujuk FDS Rev 1, P&ID Rev 1 dan Alarm DB Rev 0.
> - Alarm H `PT-103` (15,5 bar(a)) dan `PAH-106` (17,5 bar(a)) tercatat di Alarm DB Rev 0, Kelas 2.
> - `PSV-101`: set **16,1 barg ASUMSI** (TBD-01, dikonfirmasi HAZOP/LOPA PSTF 2), orifice API 526 **K** (perlu 880,1 mm², backpressure flare 2 bar(a); `CALC_API520_PSV` rev 2.1); `RANGE_MAX` 16 → 25 bar(g); `DATA_STATUS` PLACEHOLDER → ASUMSI. PLACEHOLDER tinggal `TSHH-102`.
> - Teks `TV-109` dirapikan (rujukan CV_L EST dihapus; ukuran badan 8" tetap).
> - Dokumen terkendali: `07_FINAL_DELIVERABLES/reports/dokumen_terkendali/IDX-IC-DME-REA-001_Rev2.tex`; native Excel `A5_Master_Instrument_Index_IO_List_Rev2.xlsx` di Drive serahan.
>
> ✅ **2026-12-20 (LOG-144): IDX-IC-DME-REA-001 Rev 1 (IFU)**, hasil finalisasi sizing awal yang disetujui Dosen Pembimbing. Hanya kolom `SETPOINT_ALARM` dan `DATA_STATUS` yang berubah (11 tag); jumlah tag dan I/O tetap (59 tag, 29 I/O fisik).
> - Kv normal/maks./min., ukuran badan dan bukaan kini tercatat untuk semua 9 katup kendali (TV-104, PV-103, TV-109, PV-111, LV-113, PV-116A/B baru; FV-101, LV-105 ditambah ukuran badan), dari `CALC_ISA75_ControlValve` rev 2.0.
> - PSV-102: orifice API 526 **E** (skenario penentu overfill cair; kebakaran lebih kecil), dari `CALC_API520_PSV` rev 2.0.
> - `DATA_STATUS` PSV-102, PV-116A, PV-116B: PLACEHOLDER → ASUMSI. PLACEHOLDER tinggal PSV-101 (set TBD-01) dan TSHH-102 (HAZOP/LOPA), keduanya lingkup PSTF 2.
> - Temuan: LV-105 butuh badan 3" pada line 2" dan TV-104 badan 6" pada line 4" (dikaji PSTF 2 dengan data vendor).
>
> ✅ **2026-12-20 (LOG-143): IDX-IC-DME-REA-001 Rev 0 (IFU)**, disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng. Isinya 59 tag: AI 14, AO 9, DI 3, DO 3 (29 I/O fisik), Soft 22 dan Mechanical 8. Index sudah dicek silang dengan P&ID Rev 0 (validator 0 ERROR 0 WARNING), HMB DWSIM (S-102 8.321 kg/h; S-104/S-105 250 °C dan 14,7 bar(a); S-107 89 °C), FDS Rev 0 (§1.1, Tabel 6.1, §6.2, §7.3 posisi gagal katup), URS Rev 1, dan Alarm DB Rev 0.6.
> - Nilai teknis tidak berubah.
> - Kolom `SETPOINT_ALARM` kini merujuk FDS Rev 0 dan P&ID Rev 0, menggantikan rujukan lama FDS Rev 0.5.1 dan Rev E.
> - Alarm H PT-103 dan PAH-106 ditandai belum tercatat di Alarm DB Rev 0.6.
> - Sizing katup yang masih TBD dan set PSV-101 (TBD-01) ditandai untuk PSTF 2 (sizing katup diselesaikan di Rev 1, LOG-144).
> - `DATA_STATUS` tetap ASUMSI/PLACEHOLDER karena nilainya diverifikasi lagi pada spesifikasi ISA S20 dan sizing PSTF 2.
> - Tab `IO_List` (FILTER otomatis) dan `Catatan` di Sheets sudah diperbarui.
> - Dokumen terkendali: `07_FINAL_DELIVERABLES/reports/dokumen_terkendali/IDX-IC-DME-REA-001_Rev1.tex` (Index + IO List; Rev 0 diganti Rev 1 di LOG-144). Native Excel: `A5_Master_Instrument_Index_IO_List_Rev1.xlsx` di Drive serahan.

> ✅ **2026-12-20 (LOG-137):** **59 tag**. Ditambah `TAL-104` (L 240 °C) dan `LAH-105` (H 75 %), yang sebelumnya hanya disebut di FDS §6.2 (WARNING `validate_tags.py`). CSV disinkron penuh dari Sheets via `pull:sheets`, sekaligus membawa setpoint alarm FDS Rev 0.5.1 (`PT-103` H, `TAH-104`, `LAL-105`, `PAH-106`, `LAL-113`, toleransi kontroler) yang sudah ada di Sheets sejak 13 Des tetapi belum ter-pull.

> 🗄️ **Riwayat Rev D (2026-12-13, LOG-102/LOG-103; sudah digantikan, kini 59 tag).** Saat itu CSV berisi **57 tag** sesuai P&ID PID-IC-DME-REA-001 Rev D (disetujui PM 13 Des 2026). Tab `Instrument_Index` di Google Sheets sudah disamakan dengan CSV ini (A1:O58, LOG-103), jadi `pull:sheets` kembali aman.
> - Topologi: P-101A/B → T-101 drum bertekanan.
> - FIC-101 opsi B: FE/FT/FIC/FV-101 di S-102 (line 1002), range 0–11.000 kg/h ≙ 0–25 kPa (LOG-105; dulu 0–43,8 kPa), Kv 9,36/12,57/4,30 (normal/maks./min.).
> - LV-105 di S-103 (line 1003), Kv 11,87/22,93/4,45 (LOG-105; dulu 11,9/14,8).
> - PT-106 0–25 bar(a); PSV-102 set 19 barg (LOG-105, Rev E; dulu 17 barg); SP PIC-116 16,7 bar(a); PI-107 di header isap P-101A/B.
> - PI-108 → PI-108A/B.
> - Tag baru: PI-106, PAH-106, HS-115A/B, YL-115A/B, PT-116, PIC-116, PV-116A/B.
>
> ✅ **WO-031 (2026-11-26, LOG-086; L diperbarui LOG-099/LOG-100):** `TAL/TAH/TAHH-101` = **240**/360/400 °C. Nilai semula 250/360/400 °C (Ihsan) **diterima dosen pada Bimbingan 8 (19 Nov 2026)**. L diturunkan ke 240 °C, **disetujui dosen PSTF 1 (Pak Thomas Oka Pratama) 13 Des 2026**, karena 250 °C sama dengan SP TIC-101 sehingga alarm aktif saat operasi normal (ISA-18.2). Status `ASUMSI`.

> 🔁 **Rev C data (2026-11-12, LOG-082):** 46 tag, mendahului gambar P&ID Rev C (WO-026). Tambahan dari keputusan WO-025 dan arahan Bimbingan 6: penanda L/H/HH `TAL/TAH/TAHH-101` (nilai dari WO-031), `PIC-103`/`PV-103` (tekanan balik S-107), `TIC-104`/`TV-104` (minyak panas E-101), `PT-111`/`PIC-111`/`PV-111` (kukus sisi cangkang R-101), `PDT-112`/`PDAH-112` (ΔP unggun), `LT-113`/`LIC-113`/`LV-113`/`LAL-113` (level air ketel R-101). `LV-105` pindah ke aliran masuk T-101 (T-101 sebelum P-101, LOG-081). Tag SIS 102 ditandai lingkup PSTF 2. Nomor line memakai format 6 segmen Legend Rev 1. IO_List: 22 I/O (13 AI, 7 AO, 1 DI, 1 DO).

> 🗄️ **Riwayat status data (LOG-036; kini lihat catatan Rev 2 di atas).** Sejak 2026-11-04 daftar tag **diturunkan dari Draf P&ID `PID-IC-DME-REA-001` Rev B**: 30 tag, satu baris per instrumen yang digambar, ditambah `FE-101` (orifice dari kalkulator, belum digambar). Rentang dan setpoint kontrol adalah usulan agent dari titik operasi HMB (`ASUMSI`). Setpoint trip SIS dan alarm `TBD` dari HAZOP/LOPA dan rasionalisasi alarm (`PLACEHOLDER`). Baris contoh bootstrap (LOG-004), termasuk loop 2xx Area 2, sudah dihapus. Master ada di **Google Sheets**; CSV ini hanya snapshot dari `tools/sync/pull_sheets.js` dan **tidak boleh diedit langsung**.

> 📄 **Master Google Sheets** (dibuat 2026-11-03, LOG-010): [Master Instrument Index & IO List DME Area 1](https://docs.google.com/spreadsheets/d/1-BvV9mhCch-APvT72VyMZlRTp4wXACQ_lQA2tuYV5kM/edit). Tab `Instrument_Index` (diisi manual, kolom sama dengan CSV + kolom `DATA_STATUS`), `IO_List` (formula `FILTER` dari Instrument_Index, tanpa tag `Mechanical` dan `Soft`, + ringkasan jumlah per IO_TYPE), `Catatan` (status & inkonsistensi). Sinkronisasi pertama Sheets → CSV: 2026-11-03 (LOG-012), menambah kolom `DATA_STATUS`; nilai lain tidak berubah.

> 🔄 **Cara memperbarui CSV ini** (jangan edit CSV langsung): di Sheets buka tab `Instrument_Index` → *File → Download → Comma Separated Values (.csv)*, lalu jalankan `npm run pull:sheets -- --key instrument_index --from-file <path-csv>`. Tambahkan `--dry-run` untuk melihat ringkasan perbedaan tanpa menulis. Skrip menolak CSV tanpa kolom wajib atau dengan `TAG_NUMBER` kosong/ganda.

## 1. Aturan Penomoran Tag (lihat juga Blueprint §2.3)
- Format instrumen: `<huruf fungsi ISA-5.1>-<area><nomor loop>`, contoh `FT-101`, `TIC-102`.
- Digit pertama nomor loop = area pabrik: **1xx** Area 1 reaktor (firma ini), **2xx** Area 2 distilasi 1, **3xx** Area 3 distilasi 2 (LOG-015). Index firma Area 1 hanya berisi tag **1xx**; tag 2xx/3xx hanya boleh muncul sebagai sinyal antarmuka.
- Huruf pertama = variabel terukur (`T`, `P`, `F`, `L`, `A`); huruf berikutnya = fungsi (`I` indikator, `C` kontroler, `T` transmitter, `V` katup, `S` switch, `A` alarm).
- Tag peralatan di kolom lokasi wajib memakai **tag pabrik** dari `tag_map.csv`, bukan tag DWSIM.

## 2. Konvensi Isi (LOG-036)
- `IO_TYPE`: `AI`/`AO`/`DI`/`DO` = I/O fisik; `Soft` = fungsi di DCS/SIS tanpa I/O fisik (kontroler `FIC`/`TIC`/`LIC`, alarm `TAH`/`LAL`/`XA`, trip `TSHH`); `Mechanical` = tanpa sinyal (elemen `TE`/`FE`, gauge `PI`/`LG`, `PSV`). Tab `IO_List` mengecualikan `Soft` dan `Mechanical`.
- Item perpipaan (katup tangan `HV`, check valve `NRV`, strainer `ST`) masuk line list/valve list, **tidak** masuk index. `validate_tags.py` mengecualikannya.
- Elemen SIS redundan ditulis per kanal (`TE-102A`, `TE-102B`, `TE-102C`); di gambar boleh disingkat `TE-102A/B/C`.
- Catatan inkonsistensi re-audit 2026-11-03 (REAC-01/C-01, tag C&E tanpa index, alarm PIC-201) sudah selesai: tag kini sama dengan P&ID, C&E, alarm database, dan FDS Rev 0.4.

## 3. Kolom CSV
`TAG_NUMBER, P_AND_ID_NO, SERVICE_DESCRIPTION, LOCATION, LINE_EQUIPMENT_NO, SIGNAL_TYPE, IO_TYPE, RANGE_MIN, RANGE_MAX, ENG_UNIT, SETPOINT_ALARM, FAIL_MODE, CONTROLLER_TYPE, SAFETY_CRITICAL, DATA_STATUS`

`DATA_STATUS`: `PLACEHOLDER` (nilai belum ada sumber, mis. setpoint TBD) atau `ASUMSI` (tag dari P&ID, nilai usulan beralasan). Status lebih tinggi setelah dikonfirmasi PIC. Daftar kolom wajib ada di `required_columns` registry.

## 4. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Antigravity (AI) | Draf awal dari skrip bootstrap. |
| 0.2 | 2026-11-03 | Claude Code (AI) | Status → Draft; catatan inkonsistensi tag (LOG-004). |
| 0.3 | 2026-11-03 | Claude Code (AI) | Master dipindah ke Google Sheets; `google_ref` diisi (LOG-010). |
| 0.4 | 2026-11-03 | Claude Code (AI) | CSV disinkron dari Sheets via `pull_sheets.js`: + kolom `DATA_STATUS` (LOG-012). |
| 0.5 | 2026-11-03 | Claude Code (AI) | `REAC-01` → `R-101` (tag_map FINAL) di Sheets lalu disinkron; reviewer Altaf (LOG-016). |
| 0.6 | 2026-11-04 | Claude Code (AI) | Index dibangun ulang dari Draf P&ID PID-IC-DME-REA-001 Rev B (30 tag, FCV-101 → FV-101, ESDV-101 → XV-102, + SIS 2oo3 TE-102A/B/C/TSHH-102); loop 2xx dihapus; IO_List mengecualikan `Soft`; disinkron via `pull_sheets.js` (LOG-036). Perlu review JN/AL. |
| 0.7 | 2026-11-12 | Claude Code (AI) | Rev C data: +16 tag (loop 101 L/H/HH, 103, 104, 111, 112, 113), LV-105 di aliran masuk T-101, SIS 102 → lingkup PSTF 2, nomor line 6 segmen; Sheets diperbarui lalu disinkron via `pull_sheets.js`; `validate_tags.py` 0 ERROR 0 WARNING (LOG-082). Gambar P&ID Rev C menyusul (WO-026, JN). |
| 0.8 | 2026-11-26 | Claude Code (AI) | Setpoint `TAL/TAH/TAHH-101` = 250/360/400 °C (WO-031, diterima dosen Bimbingan 8) dan keterangan `TT-101`; status → `ASUMSI`; Sheets diperbarui lalu disinkron via `pull_sheets.js`; `validate_tags.py` 0 ERROR 0 WARNING (LOG-086). |
| 0.9 | 2026-12-13 | Claude Code (AI) | `TAL-101` L 250 → 240 °C (disetujui dosen PSTF 1, 13 Des 2026; WO-031) dan keterangan `TT-101`, disalin dari Sheets ke CSV hanya untuk dua baris itu (LOG-100). Baris loop 101 lain di Sheets sudah berisi nilai LOG-098 dan belum disinkron ke CSV. |
| 1.0 | 2026-12-13 | Claude Code (AI) | Rev D (repo saja, Sheets belum): 46 → 57 tag; loop 101 ke S-102 (opsi B, CALC rev 1.3), LV-105 ke S-103, PT-106/PSV-102 untuk drum bertekanan, PI-108A/B, loop 115 (HS/YL P-101A/B) dan 116 (PT/PIC/PV-116A/B blanket N2) (LOG-102). |
| 1.1 | 2026-12-13 | Claude Code (AI) | Sheets `Instrument_Index` disamakan dengan CSV Rev D 57 tag setelah PNG Rev D disetujui PM (LOG-103). |
| 1.2 | 2026-12-13 | Claude Code (AI) | Basis sizing FDS §1.1 (PM): FE-101 0–25 kPa, Kv FV-101/LV-105 normal/maks./min., PSV-102 set 19 barg, SP PIC-116 16,7 bar(a), PT-106 ~16,7 bar(a); Sheets ikut diperbarui (LOG-105). |
| 1.3 | 2026-12-20 | Claude Code (AI) | 59 tag: + `TAL-104`, `LAH-105`; setpoint alarm FDS Rev 0.5.1 dari Sheets ikut tersinkron (LOG-137). |
| Rev 0 | 2026-12-20 | Claude Code (AI) | Terbitan pertama IDX-IC-DME-REA-001 Rev 0 (IFU), disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng. Cek silang dengan P&ID Rev 0, HMB, FDS Rev 0, URS Rev 1, dan Alarm DB Rev 0.6. Kolom `SETPOINT_ALARM` (25 baris) kini merujuk FDS Rev 0 dan P&ID Rev 0. Alarm H PT-103 dan PAH-106 ditandai belum ada di Alarm DB. Item TBD ditandai PSTF 2. Tab `Catatan` Sheets diperbarui. Snapshot ditarik via `pull_sheets.js`. Nilai teknis tidak berubah (LOG-143). |
| Rev 1 | 2026-12-20 | Claude Code (AI) | Rev 1 (IFU) setelah sizing awal disetujui Dosen Pembimbing: `SETPOINT_ALARM` 11 tag diisi Kv/ukuran badan/bukaan (CALC_ISA75 rev 2.0) dan orifice PSV-102 E (CALC_API520 rev 2.0); FE-101 merujuk CALC_ISO5167 rev 2.0; `DATA_STATUS` PSV-102, PV-116A/B → ASUMSI. Sheets diperbarui lalu snapshot ditarik via `pull_sheets.js` (LOG-144). |
| Rev 2 | 2026-12-21 | Claude Code (Rakai) | Rev 2 (IFU) rujukan final (audit LOG-147, keputusan revisi disetujui): `SETPOINT_ALARM` 21 baris ke FDS Rev 1 / P&ID Rev 1 / Alarm DB Rev 0; PT-103 H dan PAH-106 tercatat di Alarm DB Rev 0; PSV-101 set 16,1 barg ASUMSI orifice K (CALC_API520 rev 2.1), RANGE_MAX 25 bar(g), DATA_STATUS ASUMSI; teks TV-109 dirapikan; tab `Catatan` diperbarui. Sheets diperbarui lalu snapshot ditarik via `pull_sheets.js` (LOG-148). |
