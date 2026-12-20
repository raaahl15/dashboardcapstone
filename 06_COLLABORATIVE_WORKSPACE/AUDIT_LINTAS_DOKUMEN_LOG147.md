---
id: "AUD-IC-DME-REA-147"
title: "Audit Lintas Dokumen Area 1 sebelum Pembaruan Laporan (LOG-147)"
category: "Audit Report"
standard: "Kriteria proyek: satu sumber data (HMB DWSIM), rujukan revisi berlaku, tag = Master Instrument Index"
target_files: []
generated_by: "Claude Code (Rakai) atas permintaan PM, 2026-12-21"
source_data:
  - "DME.dwxmz / hmb_streams.json, tag_map.csv, RFP_KAK-IC-DME-2026-001.md"
  - "URS Rev 1, FDS Rev 0 (mirror + tex), IDX Rev 1 (CSV + tex), EST Rev 1, DBS Rev 1 (tex)"
  - "DXF BFD Rev 0, PFD Rev 0, PID Rev 0, LEG Rev 2, TPL Rev 2, LIB-001..007 Rev 0 (teks diekstrak ezdxf)"
  - "CALC_*.csv (ISA75, ISO5167, API520, LineSizing, ASME VIII, Thermowell), Alarm DB, C&E, PRO-IC-DME-GEN-001, Matrix Daftar Dokumen"
author: "Rahul Ghulam Hidayatulloh (PM)"
reviewer: ""
status: "Draft"
review_evidence: ""
google_ref: ""
last_updated: "2026-12-21"
tags: ["Audit", "Konsistensi", "Pra-Laporan"]
---

# Audit Lintas Dokumen Area 1 (LOG-147)

Audit ini dijalankan sebelum Laporan diperbarui. Belum ada dokumen yang direvisi; berkas ini hanya berisi daftar revisi yang diperlukan. Laporan PSTF 1 tidak ikut diaudit.

## 1. Yang sudah konsisten (tidak perlu revisi)

- **Data proses.** HMB DWSIM (S-101 sampai S-107 dan S-114: T, P, laju massa dan molar, fraksi uap, komposisi; beban P-101 5,6 kW, E-101 4.726,1 kW, R-101 −733 kW, E-102 3.245,6 kW) sama di PFD Rev 0, tabel aliran P&ID Rev 0, BFD Rev 0, URS Rev 1, FDS Rev 0 dan DBS Rev 1.
- **Data aliran di RFP.** Fraksi mol S-08 sampai S-11 sama dengan RFP Tabel 1.
- **Tag instrumen.** Validator tag dijalankan ulang pada 59 tag dengan P&ID Rev 0 DXF, Index CSV, Alarm DB, C&E dan mirror FDS: 0 ERROR, 0 WARNING.
- **I/O.** IO List berisi 14 AI, 9 AO, 3 DI dan 3 DO (29 titik), sama di IDX Rev 1, DBS Rev 1 dan EST Rev 1.
- **Nomor jalur.** Tujuh nomor jalur sama di PFD, P&ID, LEG Rev 2 tabel D, Index dan URS. Ukurannya sama dengan CALC_LineSizing: 3", 2", 2", 6", 6", 3" dan 1-1/2".
- **Batas alarm dan toleransi.** Nilai ini sama di FDS Tabel 6.1/6.2, IDX, catatan D P&ID, URS dan DBS:
  - TAL/TAH/TAHH-101 240/360/400 °C
  - TAL/TAH-104 240/260 °C
  - LAL/LAH-105 25/75 %
  - LAL-113 30 %
  - PAH-106 17,5 bar(a)
  - PT-103 H 15,5 bar(a)
  - PDAH-112 +25 kPa
- **Hasil sizing awal.** Kv, ukuran badan dan bukaan sembilan katup kendali, FE-101 (β 0,587, d 30,82 mm) dan PSV-102 orifice E sama antara CALC (rev 2.0), IDX Rev 1 dan DBS Rev 1.
- **Bejana T-101.** Hasil CALC: tebal perlu 14,6 mm (dipakai 16 mm), MAWP 21,3 barg, hold-up 11,3 menit. Angka ini sesuai FDS §1.1 (19 barg, pelat 16 mm, D 1,4 × 2,8 m) dan EST.
- **Posisi aman katup (FC/FO).** Sama di P&ID, IDX dan FDS §7.3.

## 2. Daftar revisi yang diperlukan

Prioritas: **A** = isi teknis atau rujukan dokumen terkendali/gambar IFC/IFU yang dibaca penilai; **B** = rujukan revisi usang atau catatan; **C** = companion repo dan administrasi.

| No | Dokumen | Temuan | Usulan revisi | Prio |
| :---: | :--- | :--- | :--- | :---: |
| 1 | FDS-IC-DME-REA-001 Rev 0 (Gdoc terkendali + master, tex, mirror) | Masih merujuk "Draf P&ID PID-IC-DME-REA-001 Rev E" (Status isi, Bab 1 rujukan, Bab 2, Tabel 2.1, langkah start-up 2), "IDX-IC-DME-REA-001 Rev D" dan "DBS Rev 0" | Naik **Rev 1**. Rujukan diganti: P&ID Rev 0 (IFC), IDX Rev 1, DBS Rev 1, EST Rev 1 | A |
| 2 | FDS Rev 0 §1.1 dan Tabel 6.1 | Hasil sizing LOG-144 belum ada: PV-103, TV-104, TV-109, PV-111, LV-113, PV-116A/B, PSV-102 orifice E, T-101 MAWP 21,3 barg. Temuan LV-105 3" pada line 2" dan TV-104 6" pada line 4" belum dicatat. Tabel 6.1 FIC-101 masih menulis "CALC_ISO5167 rev 1.4" | Tabel §1.1 dilengkapi sesuai DBS Rev 1 Tabel 7.2; rev kalkulator ditulis 2.0 | A |
| 3 | FDS Rev 0 riwayat revisi | Kolom penulis Rev 0.4 sampai 0.5.4 berisi "Claude Code (AI)" / "Claude (AI)" | Diganti nama penanggung jawab (PIC FDS), sesuai aturan tanpa "AI" | B |
| 4 | P&ID PID-IC-DME-REA-001 Rev 0 (IFC) | Catatan I masih menulis "PV-103, TV-104, PV-111, LV-113, PV-116A/B SIZING TBD (ISA-75)", padahal sudah dihitung di LOG-144. PSV-102 belum mencantumkan orifice E | Naik **Rev 1** (IFC). Catatan I diganti "sizing awal per IDX Rev 1 / CALC_ISA75 rev 2.0; PSV-102 orifice E"; dua temuan ukuran badan katup dicatat | A |
| 5 | P&ID Rev 0 | Ukuran line utilitas (HOR untuk TV-104 4", CW untuk TV-109 8", MPS untuk PV-111 2") dan nomor jalurnya belum digambar. LEG aturan G: utilitas diberi nomor saat dirutekan | Cukup dicatat sebagai butir PSTF 2 di catatan P&ID; tidak harus digambar sekarang | B |
| 6 | PFD PFD-IC-DME-REA-001 Rev 0 (IFC) | Tabel REFERENCE DWG: "PID-IC-DME-REA-001 / DRAFT P&ID AREA 1 REV E" | Naik **Rev 1**: rujukan menjadi "P&ID AREA 1 REV 0". Isi HMB tidak berubah | A |
| 7 | BFD-IC-DME-REA-001 Rev 0 (IFU) | Catatan 3 "DETAIL ON PFD REV E", catatan 8 "SEE P&ID REV E", REFERENCE DWG "PROCESS FLOW DIAGRAM AREA 1 REV E" | Naik **Rev 1**: rujukan ke PFD Rev 0 dan P&ID Rev 0 | A |
| 8 | BFD Rev 0 | Blok P-101A/B menulis "ELECTRIC MOTOR ~6,6 kW" (hidraulik FDS §1.1), sedangkan PFD/URS/HMB menulis 5,6 kW (DWSIM) | Di Rev 1 ditulis "5,6 kW (DWSIM); ~6,6 kW hidraulik FDS §1.1" supaya tidak terbaca berbeda | B |
| 9 | LEG-IC-DME-GEN-001 Rev 2 (IFU) | Catatan 4 di kelima lembar dan judul tabel D: "PID-IC-DME-REA-001 REV E"; contoh "AS PID-IC-DME-REA-001 REV E" | Naik **Rev 3**: rujukan ke P&ID Rev 0 | A |
| 10 | LEG Rev 2 tabel loop | Baris 104 hanya menulis "TAH-104" (TAL-104 tidak ada); baris 105 "LG/LAL-105" (LAH-105 tidak ada). Keduanya ditambahkan di P&ID Rev 0 / IDX 59 tag | Di Rev 3 ditambah TAL-104 dan LAH-105 | A |
| 11 | LEG Rev 2 tabel E | Kode DME tertulis "DME PRODUCT, LIQUID (>99.9 %)", padahal RFP §2.2 menulis > 99,99 % mol (sudah tercatat terbuka sejak LOG-139) | Di Rev 3 ditulis ">99.99 mol%" | A |
| 12 | TPL-IC-DME-GEN-001 Rev 2 | Tabel REFERENCE DWG bawaan template: "LEG-IC-DME-GEN-001 P&ID LEGEND REV 1", "LIB-IC-DME-GEN-001 ISO 10628 EQUIPMENT SYMBOLS" dan "LIB-002 ISA-5.1 INSTRUMENT SYMBOLS" tanpa nomor rev. Status bawaan IFR | Naik **Rev 3**: LEG Rev 2 (atau Rev 3), LIB-001/002 Rev 0, ISA-5.1-2024. Status bawaan IFR boleh tetap karena template diisi per gambar. Companion `source_data` masih "PFD Rev E (title block)" | B |
| 13 | TPL companion md | `source_data` merujuk PFD Rev E dan PRO Rev C/E; tidak ada catatan bahwa template Rev 2 sudah dipakai PFD/P&ID/BFD/LEG Rev 0/2 | Diperbarui bersama TPL Rev 3 | C |
| 14 | LIB-IC-DME-GEN-001..007 Rev 0 | Isi dan kop sudah sesuai (IFU, TPL Rev 2, rujukan silang LIB Rev 0). Satu temuan: LIB-001 catatan 2 menyebut 296 blok, sedangkan legenda memakai 135 blok. Ini bukan konflik | **Tidak perlu revisi** | – |
| 15 | URS-IC-DME-REA-001 Rev 1 (Gdoc + tex + docx) | Tabel rujukan: "PID-IC-DME-REA-001 Rev E – Draf P&ID", "FDS Rev 0.5.4", "IDX Rev D (57 tag)", "DBS Rev 0", "EST Rev 0". Bab 1.2 dan 6.7 masih menulis "Draf P&ID" | Naik **Rev 2**: rujukan ke P&ID Rev 0 IFC, FDS Rev 0 (atau Rev 1), IDX Rev 1, DBS Rev 1, EST Rev 1 | A |
| 16 | URS Rev 1 Bab 8 (TBD) | TBD-02 masih berisi sizing FV-101/LV-105/TV-109 sebagai butir terbuka dengan angka lama; sizing awal semua katup sudah selesai (LOG-144). TBD-06 "digambar di P&ID Rev C (JN)" | Di Rev 2, TBD-02 ditutup ("sizing awal selesai, IDX Rev 1/DBS Rev 1; final dengan data vendor PSTF 2"); TBD-06 merujuk P&ID Rev 0 | A |
| 17 | IDX-IC-DME-REA-001 Rev 1 (tex + xlsx) | Paragraf IO List: "kebutuhan I/O menjadi 35 titik (EST-IC-DME-REA-001 Rev 0)" | Rujukan diganti EST Rev 1 (bisa sekaligus dengan revisi IDX berikut) | B |
| 18 | IDX Rev 1 (Sheets + CSV) baris TV-109 | Kolom setpoint: "butterfly 8" (= line, EST CV_L 8")". Kategori CV_L sudah tidak ada sejak EST Rev 1 (satu harga CV untuk semua ukuran) | "(EST CV_L 8")" dihapus | B |
| 19 | IDX Rev 1 baris PSV-101 dan CALC PSV-101 | IDX menulis "Set: TBD" dengan rentang 0–16 bar(g). `inputs/PSV-101.yaml` masih memakai set 16,0 barg (bersumber "Index 'Set: 16.0 bar(g)' data contoh") dan tekanan balik atmosfer, padahal DBS menetapkan flare 2 bar(a). Akibatnya set 16,0 barg di kalkulator lebih rendah dari syarat alarm H PT-103 (set ≥ ~16,1 barg, FDS §6.2) | Sumber di yaml dikoreksi (Index sudah TBD); set 16,1 barg dan tekanan balik 2 bar(a) diusulkan sebagai asumsi awal; dihitung ulang (orifice K kemungkinan tetap). DBS Tabel 7.2 diberi catatan basis asumsi. Rentang PSV-101 di IDX disamakan | A |
| 20 | DBS-IC-DME-REA-001 Rev 1 | Konsisten dengan dokumen lain. Satu hal: PSV-101 "Orifice K (awal)" belum menyebut basis set 16,0 barg asumsi | Ikut revisi bila No. 19 dikerjakan (Rev 2); kalau tidak, cukup tetap | B |
| 21 | Master Alarm Database ISA-18.2 (CSV + md) | Masih Rev 0.6 status **Draft**, padahal dirujuk sebagai basis di FDS/URS/DBS/P&ID. Alarm PAH-106 (17,5 bar(a)) dan alarm H PT-103 (15,5 bar(a)) belum ada (sudah tercatat terbuka). `source_data` md masih "Draf P&ID Rev B + Index Rev C". Kolom `PRIORITY_EEMUA_191` berisi kelas Class 1–3 | Dinaikkan ke **Rev 0 (IFU)** setelah PAH-106 dan PT-103 H ditambahkan (Class 2/3); rujukan sumber ke P&ID Rev 0/IDX Rev 1; kolom prioritas diberi nama yang sesuai isinya | A |
| 22 | Cause & Effect Matrix ESD (CSV + md) | Status Draft, `source_data` "Draf P&ID Rev B". Isi (TSHH-102 → XV-102/XY-102, P-101, XA-102) sama dengan P&ID Rev 0 dan FDS §7.2 | Hanya rujukan sumber diperbarui; isi tetap PSTF 2 (setpoint/SIL TBD) | C |
| 23 | tag_map.csv + tag_map.md | Baris T-101: "15,5 bar(a), desain 17 barg prelim." harus 16,7 bar(a) operasi, desain 19 barg (FDS §1.1). P-101A/P-101B berstatus "USULAN" padahal sudah di PFD/P&ID Rev 0 IFC | T-101 dikoreksi, P-101A/B jadi FINAL; companion naik rev. Validator dan hmb sync dijalankan ulang | A |
| 24 | hmb_streams.md / DME.md | hmb_streams.md §3 merujuk "EST Rev 0, Bab 4" untuk produksi 47.132 t/tahun; DME.md menyebut "kondisi tekanan desain Rev E". Status companion masih "Review Internal" | Rujukan ke EST Rev 1 / FDS §1.1 / PFD Rev 0; status bisa naik ke ACC Pembimbing karena HMB dipakai dokumen yang sudah disetujui | C |
| 25 | tag_validation_report.md | `source_data` masih "Draf P&ID DME-PID-002 Rev B", status WIP, padahal JSON terakhir (20 Des) sudah dari P&ID Rev 0 dengan 0 ERROR | Companion diperbarui; JSON dibuat ulang (hasil sama, 0/0) | C |
| 26 | Master_Instrument_Index_DME.md | Catatan "Rev D … 57 tag" dan "Draf P&ID Rev B" masih tampil sebagai status aktif di bagian atas | Dirapikan: status aktif = IDX Rev 1, 59 tag; catatan lama dipindah ke riwayat | C |
| 27 | PRO-IC-DME-GEN-001 Rev E (Gdoc + md) | Masih "Draf untuk disepakati PM Area 1-3", status Draft. Kode STATUS IFR/IFA/IFC/IFU (keputusan PM 20 Des 2026) belum masuk, padahal dipakai semua gambar dan dokumen. Tabel pemetaan nomor lama masih memakai revisi saat itu (IDX Rev D, gambar Rev E, URS/EST/DBS Rev 0, LIB Rev A) | Naik **Rev F**: bagian kode status ditambahkan, kolom "revisi berlaku" diperbarui (URS Rev 1, FDS Rev 0, PFD/P&ID/BFD Rev 0, IDX Rev 1, EST Rev 1, DBS Rev 1, LEG Rev 2, TPL Rev 2, LIB Rev 0). Persetujuan PM Area 2/3 tetap terbuka | B |
| 28 | RFP_KAK-IC-DME-2026-001.md (ringkasan) | Padanan tag "ESDV saluran masuk umpan → ESDV-101, sudah ada di index"; sekarang XV-102/XY-102. Tabel serahan §6 masih merujuk "Laporan Bab 1.3" dan "FDS-IC-DME-2026-001" (nomor lama) | Padanan diganti XV-102; kolom padanan diisi nomor dokumen terkendali (URS/FDS/DBS/EST/PFD/PID). PDF RFP asli tidak berubah | C |
| 29 | Matrix Kelengkapan (Sheets, Daftar Dokumen) | Baris 24 "Sumber LaTeX PSTF1 LOG-120.zip" berasal dari sebelum dokumen Rev 0/1 (LOG-139 sampai 146) | ZIP dibangun ulang setelah semua revisi di atas dan Laporan selesai. Baris Laporan sudah "Perlu revisi" | C |
| 30 | `_backup` generator / mirror Gdoc | Setiap dokumen yang naik revisi (FDS, URS, PFD, P&ID, BFD, LEG, TPL, Alarm DB) perlu dibangun ulang dari generator/Gdoc. Berkas Drive lama diarsipkan `_preLOGnnn` | Bagian dari pekerjaan revisi | C |

## 3. Urutan revisi yang disarankan

1. Data dasar: `tag_map` (No. 23), PSV-101 yaml dan hitung ulang (No. 19), Alarm DB Rev 0 (No. 21), C&E (No. 22).
2. Gambar: P&ID Rev 1 (No. 4), lalu PFD Rev 1 (No. 6), BFD Rev 1 (No. 7–8), LEG Rev 3 (No. 9–11), TPL Rev 3 (No. 12–13).
3. Dokumen terkendali: FDS Rev 1 (No. 1–3), URS Rev 2 (No. 15–16), IDX (No. 17–19), DBS (No. 20, bila perlu), PRO Rev F (No. 27).
4. Companion dan administrasi: No. 24–26, 28–30.
5. Laporan diperbarui terakhir, merujuk revisi yang sudah berlaku.

Semua revisi di atas hanya rujukan atau penyelarasan. Tidak ada nilai desain HMB yang perlu berubah. Satu-satunya hitungan ulang ada di No. 19 (asumsi set dan tekanan balik PSV-101); revisi ini perlu persetujuan PM dan dosen sebelum dikerjakan.

## Riwayat

| Versi | Tanggal | Penulis | Catatan |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-12-21 | Rahul Ghulam Hidayatulloh (PM), disusun Claude Code (Rakai) | Audit pertama sebelum pembaruan Laporan (LOG-147) |
