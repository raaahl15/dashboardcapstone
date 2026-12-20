---
id: "SAFE-ALARM-DME-001"
title: "Database Pengelolaan & Rasionalisasi Alarm"
category: "Functional Safety"
standard: "ANSI/ISA-18.2-2016 / EEMUA Publication 191"
target_files:
  - "Master_Alarm_Database_ISA182.csv"
generated_by: ""
source_data:
  - "Alarm yang digambar di P&ID PID-IC-DME-REA-001 Rev 1 (IFC) dan terdaftar di IDX-IC-DME-REA-001 Rev 2; batas alarm FDS-IC-DME-REA-001 Rev 1 §6.2 (TAL/TAH/TAHH-101 WO-031, diterima dosen Bimbingan 8 dan 13 Des 2026; batas lain keputusan PM 13 Des 2026)"
author: "Altaf Ramadhan Parvez (PIC)"
reviewer: "Rahul Ghulam Hidayatulloh"
status: "ACC Pembimbing"
review_evidence: "Rev 0 (IFU) difinalkan LOG-148 atas keputusan PM yang disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng. (21 Des 2026); dicek silang dengan P&ID Rev 1, IDX Rev 2, FDS Rev 1, validator tag 0/0"
google_ref: ""
last_updated: "2026-12-21"
tags: ["Alarm Management", "ISA-18.2", "EEMUA 191"]
---

# Panduan Penggunaan: Master_Alarm_Database_ISA182.csv

> ✅ **Batas suhu bed R-101 (WO-031) sudah ditetapkan:** `TAL-101` = 240 °C, `TAH-101` = 360 °C, `TAHH-101` = 400 °C.
> - Nilai semula 250/360/400 °C dari Ihsan (WO-031), **diterima dosen pada Bimbingan 8 (19 Nov 2026)**. Dasar: titik operasi 250 °C (HMB), suhu adiabatik 371,2 °C (Bab 1, Pers. 1.2), batas deaktivasi katalis 400 °C (Turton).
> - L diturunkan dari 250 ke **240 °C**, **disetujui dosen PSTF 1 (Pak Thomas Oka Pratama) 13 Des 2026** (LOG-099). Alasannya, L 250 °C sama dengan SP `TIC-101`, sehingga alarm aktif saat operasi normal (ISA-18.2).
>
> ✅ **Setpoint alarm lain mengikuti FDS Rev 1 §6.2 (keputusan PM 13 Des 2026):** `TAL/TAH-104` = 240/260 °C, `LAL/LAH-105` = 25/75 %, `PAH-106` = 17,5 bar(a), alarm H `PT-103` = 15,5 bar(a), `LAL-113` = 30 %, `PDAH-112` = +25 kPa. Nilai ini keputusan proyek dan diverifikasi ulang pada rasionalisasi alarm PSTF 2.
>
> ✅ **Rev 0 (IFU, LOG-148, 21 Des 2026).** Database difinalkan setelah keputusan PM disetujui dosen: `PAH-106` dan alarm H `PT-103` ditambahkan (Class 2), sehingga semua alarm yang digambar di P&ID Rev 1 dan tercatat di IDX Rev 2 kini ada di database (12 baris). Alarm H tekanan R-101 dipasang pada transmitter `PT-103` tanpa tag PAH terpisah, sesuai IDX dan P&ID. Kolom prioritas diberi nama `PRIORITY_ISA182` (isi Class 1–3). Revisi berikutnya setelah rasionalisasi alarm PSTF 2.

## 1. Fungsi Dokumen
Daftar alarm hasil rasionalisasi ISA-18.2: tag, tipe (L/H/LL/HH), setpoint, prioritas, respons operator, dan konsekuensi jika diabaikan.

## 2. Klasifikasi Prioritas (Rev 0; dirasionalisasi ulang di PSTF 2)
- **Class 1 (Emergency/Critical)**: `TAHH-101` (suhu bed R-101 HH), `XA-102` (trip SIS R-101, lingkup PSTF 2).
- **Class 2 (High/Medium)**: `TAH-101` (suhu bed R-101 H), `PT-103` H (tekanan R-101), `TAH-104` (keluaran E-101 H), `LAL-105` (level T-101 L), `PAH-106` (tekanan T-101 H), `LAL-113` (level air ketel R-101).
- **Class 3 (Low)**: `TAL-101` (suhu bed R-101 L), `TAL-104` (keluaran E-101 L), `LAH-105` (level T-101 H), `PDAH-112` (ΔP unggun, fouling).

`TAL/TAH/TAHH-101` dimasukkan kembali (Rev 0.4) sebagai penanda L/H/HH pada `TT-101`, sesuai arahan Bimbingan 6 dan Instrument Index Rev C. Alarm contoh lama Area 2 (`PAH/PAHH-201`, `LAL/LALL-202`, `AAL-201`) tetap dikeluarkan. Bila Area 2 menetapkan alarm kemurnian DME (S-08), batasnya mengikuti RFP KAK-IC-DME-2026-001 §2.2 dan Tabel 1: **> 99,99 % mol** (DWSIM 0,999983); nilai lama 99,90 % tidak berlaku (keputusan PM 20 Des 2026, LOG-137).

**Catatan nilai L:** sampai LOG-099, `TAL-101` (250 °C) sama dengan setpoint `TIC-101` (250 °C). Sejak 13 Des 2026, L = 240 °C, yaitu 10 °C di bawah SP `TIC-101` (SP tetap 250 °C), sehingga alarm tidak aktif saat operasi normal. Deadband dan penundaan waktu diatur saat rasionalisasi alarm.

## 3. Catatan Inkonsistensi (Re-audit 2026-11-03)
1. `AAL-201` di kolom prioritas tertulis `High (Class 2)`, sedangkan alarm Class 2 lain tertulis `Medium (Class 2)` (Rev 0: diseragamkan `High / Medium (Class 2)`, LOG-153).
2. `PAH-201` = 12,5 bar(a), sedangkan Master Instrument Index menulis alarm H `PIC-201` = 13,5 bar.
3. Batas kemurnian DME: alarm `AAL-201` = 99,90% mol, sedangkan FDS menulis 99,99%. **Selesai (LOG-137):** mengikuti RFP, > 99,99 % mol; alarm milik Area 2.
4. Peralatan `E-01`, `HEATER-01`, `PUMP-02` belum memakai tag pabrik dari `tag_map.csv`.

## 4. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Antigravity (AI) | Draf awal. |
| 0.2 | 2026-11-03 | Claude Code (AI) | Status → Draft; catatan inkonsistensi (LOG-004). |
| 0.3 | 2026-11-04 | Claude Code (AI) | Diganti dengan alarm yang digambar di P&ID PID-IC-DME-REA-001 Rev B (`TAH-104`, `LAL-105`, `XA-102`), setpoint `TBD`; alarm Area 2 dikeluarkan; catatan inkonsistensi 1–4 tidak berlaku lagi (LOG-036). Perlu review PIC (AL). |
| 0.4 | 2026-11-26 | Claude Code (AI) | + `TAL/TAH/TAHH-101` = 250/360/400 °C (WO-031, diterima dosen Bimbingan 8), + `PDAH-112` (+25 kPa) dan `LAL-113` (TBD) dari Instrument Index Rev C; prioritas usulan diperbarui (LOG-086). Perlu review PIC (AL). |
| 0.5 | 2026-12-13 | Claude Code (AI) | `TAL-101` L 250 → 240 °C, disetujui dosen PSTF 1 13 Des 2026 (WO-031); H/HH tetap 360/400 °C (LOG-100). |
| 0.6 | 2026-12-20 | Claude Code (Rakai) | `TAL-104` (240 °C) dan `LAH-105` (75 %) ditambahkan bersama P&ID Rev 0 dan Index 59 tag (LOG-142). |
| 0 | 2026-12-21 | Altaf Ramadhan Parvez (PIC); disusun Claude Code (Rakai) | Terbitan pertama (IFU, LOG-148): + `PAH-106` 17,5 bar(a) dan alarm H `PT-103` 15,5 bar(a) (Class 2); kolom `PRIORITY_EEMUA_191` → `PRIORITY_ISA182`; sumber diselaraskan ke P&ID Rev 1, IDX Rev 2, FDS Rev 1. Disetujui Dosen Pembimbing. |
