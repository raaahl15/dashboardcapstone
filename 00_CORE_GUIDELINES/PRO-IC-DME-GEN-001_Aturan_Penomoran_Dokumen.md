---
id: "PRO-IC-DME-GEN-001"
title: "Aturan Penomoran Dokumen dan Gambar Proyek Sistem I&C Pabrik DME (Area 1-3)"
category: "Reference Document"
standard: "Arahan Dosen Koordinator P13; RFP KAK-IC-DME-2026-001 Tabel 3"
target_files: []
external_files:
  - path: "01_PROJECT_WORKSPACE/00_CORE_GUIDELINES/PRO-IC-DME-GEN-001_RevF.pdf (Google Drive)"
    sha256: "ef95f1f0c8e0f12f"
    size: "239489 B, 5 halaman"
generated_by: "build_cdoc.py (CAPSTONE_DME_AREA1/03_CAD_DWG/_backup/controlled_docs_2026-12-13)"
source_data:
  - "LOG-117: pemetaan nomor lama ke pola JENIS-IC-DME-SEKSI-NNN, pilihan PM 19-12-2026"
  - "LOG-118: usulan kode seksi DS1/DS2 dan legenda LEG-IC-DME-GEN-001 (keputusan PM 19-12-2026)"
  - "LOG-120: kode jenis TPL, template gambar A3 menjadi TPL-IC-DME-GEN-001 (keputusan PM 19-12-2026)"
  - "LOG-121: pola nama dokumen eksternal STD_/REF_ dengan nomor penerbit (keputusan PM 20-12-2026)"
  - "LOG-122: kode jenis LIB, nomor tujuh library simbol DXF LIB-IC-DME-GEN-001..007 (permintaan PM 20-12-2026)"
  - "LOG-148: kode status IFR/IFA/IFC/IFU (keputusan PM 20-12-2026) dan revisi berlaku hasil audit lintas dokumen LOG-147 (disetujui PM 21-12-2026)"
author: "Claude Code (Rakai) untuk PM Area 1"
reviewer: "Rahul Ghulam Hidayatulloh"
status: "Draft"
review_evidence: ""
google_ref: "https://docs.google.com/document/d/1bL1Y8v4L1X8jN2idJqFWFhrcYYHxPxVSwt5R5CnHFN0/edit"
last_updated: "2026-12-21"
tags: ["Penomoran", "Dokumen Terkendali", "Lintas Area", "Template"]
---

# ATURAN PENOMORAN DOKUMEN DAN GAMBAR
## PROYEK SISTEM I&C PABRIK DME (AREA 1-3), RFP KAK-IC-DME-2026-001

| Informasi dokumen | Keterangan |
| :- | :- |
| Nomor dokumen | PRO-IC-DME-GEN-001 |
| Versi / status | Rev F / Draf untuk disepakati PM Area 1, 2, dan 3 |
| Berlaku untuk | Semua dokumen terkendali, gambar, dan berkas serahan PSTF 1 dan PSTF 2 |
| Dasar | Arahan Dosen Koordinator P13 (lampiran berupa dokumen terkendali bergaya ISO); RFP KAK-IC-DME-2026-001 Tabel 3; template bersama TEMPLATE_Dokumen_Terkendali (00_CORE_GUIDELINES) |
| Penerapan pertama | Area 1: LOG-117, 19 Desember 2026 |

## Document Approval

| Peran | Nama | Tanda tangan | Tanggal |
| :- | :- | :- | :- |
| Penyusun | Rahul Ghulam Hidayatulloh (PM Area 1) |  |  |
| Pemeriksa | PM Area 2 dan PM Area 3 |  |  |
| Dosen Pembimbing (approver) |  |  |  |

## Revision History

| Versi | Tanggal | Uraian perubahan | Penyusun |
| :- | :- | :- | :- |
| Rev A | 19 Desember 2026 | Draf pertama. Pola nomor tunggal untuk dokumen dan gambar, kode jenis, kode seksi, skema revisi, pola nama berkas, dan pemetaan nomor lama Area 1. | RG (PM) |
| Rev B | 19 Desember 2026 | Usulan kode seksi DS1 (Area 2) dan DS2 (Area 3); kode seksi tiga karakter; legenda bersama DME-LEG-001 menjadi LEG-IC-DME-GEN-001. | RG (PM) |
| Rev C | 19 Desember 2026 | Kode jenis baru TPL (template bersama); template gambar A3 DME_Master_Template menjadi TPL-IC-DME-GEN-001 Rev 1; di tabel REFERENCE DWG PFD/P&ID, nama berkas legenda diganti nomornya. | RG (PM) |
| Rev D | 20 Desember 2026 | Pola nama berkas dokumen eksternal (standar STD_, panduan REF_) dengan nomor asli penerbit; diterapkan pada 10 PDF rujukan di 03_CAD_DWG/symbol_libraries. | RG (PM) |
| Rev E | 20 Desember 2026 | Kode jenis baru LIB (library simbol CAD); tujuh library DXF di 03_CAD_DWG/symbol_libraries diberi nomor LIB-IC-DME-GEN-001 sampai 007 (Tabel 3); baris library simbol di Bagian 8 diperbarui. | RG (PM) |
| Rev F | 21 Desember 2026 | Bagian 5 ditambah kode status terbitan IFR/IFA/IFC/IFU (Tabel 4, keputusan PM 20 Desember 2026); ketentuan penanda revisi lama diperbarui karena semua dokumen Area 1 sudah memakai angka; Tabel 3 kolom revisi berlaku diperbarui ke revisi hasil audit lintas dokumen LOG-147 (LOG-148); contoh nama berkas Bagian 6 dan baris library di Bagian 8 diperbarui. | RG (PM) |

# 1. Tujuan dan Ruang Lingkup

Aturan ini menetapkan satu pola nomor untuk semua dokumen terkendali dan gambar proyek sistem I&C Pabrik DME, supaya nomor di kop dokumen, title block gambar, rujukan silang, nama berkas di Google Drive, dan daftar lampiran Laporan selalu sama.

Aturan berlaku untuk dokumen terkendali (URS, FDS, Design Basis, Instrument Index, estimasi biaya, dan sejenisnya), gambar (BFD, PFD, P&ID, dan gambar PSTF 2), serta nama berkas serahan. Catatan kerja internal (LOG, MoM, logbook, work order) tidak diberi nomor dokumen dan tidak ditulis ulang. Nomor tag instrumen, nomor jalur pipa, dan tag peralatan diatur di I&C Design Basis tiap area (Area 1: DBS-IC-DME-REA-001 Bagian 3), bukan di sini.

# 2. Pola Nomor

Semua dokumen dan gambar memakai pola lima segmen:

**JENIS-IC-DME-SEKSI-NNN**

| Segmen | Arti | Nilai |
| :- | :- | :- |
| JENIS | Jenis dokumen atau gambar | Kode tiga huruf dari Tabel 1 |
| IC | Disiplin | Tetap IC (Instrumentasi dan Kendali) |
| DME | Proyek | Tetap DME (Pabrik Dimetil Eter) |
| SEKSI | Seksi pabrik atau lintas area | Kode tiga karakter dari Tabel 2 |
| NNN | Nomor urut | 001, 002, dan seterusnya, per pasangan JENIS dan SEKSI |

Contoh: URS-IC-DME-REA-001 adalah URS pertama seksi reaktor (Area 1). PID-IC-DME-REA-001 adalah P&ID pertama seksi yang sama.

Ketentuan:

- Huruf kapital semua, pemisah tanda hubung, tanpa spasi.
- Revisi tidak masuk ke nomor. Revisi ditulis terpisah (kop dokumen, title block, nama berkas).
- Nomor urut tidak dipakai ulang. Dokumen yang dibatalkan tetap memegang nomornya.
- Gambar beberapa lembar memakai satu nomor; lembar ditulis di title block (SHEET 1 OF 2, SHEET 2 OF 2).
- Nomor tidak memuat tahun. Tahun dan tanggal ada di kop dokumen dan tabel revisi.

# 3. Kode Jenis

Tabel 1. Kode jenis dokumen dan gambar

| Kode | Jenis | Format serahan | Dipakai |
| :- | :- | :- | :- |
| URS | User Requirements Specification | PDF dan Word | PSTF 1 |
| FDS | Functional Design Specification dan Control Narrative (ISA-5.06.01) | PDF dan Word | PSTF 1 |
| DBS | I&C Design Basis | PDF dan Word | PSTF 1 |
| IDX | Master Instrument Index dan IO List | PDF dan Excel | PSTF 1 |
| EST | Estimasi CAPEX dan OPEX | PDF dan Excel | PSTF 1 |
| BFD | Block Flow Diagram | PDF atau PNG | PSTF 1 |
| PFD | Process Flow Diagram dengan neraca massa dan energi | PDF dan DWG | PSTF 1 |
| PID | Piping and Instrumentation Diagram (ISA-5.1) | PDF dan DWG | PSTF 1 dan 2 |
| LEG | Legenda simbol P&ID | PDF dan DWG | PSTF 1 dan 2 |
| PRO | Prosedur dan aturan proyek | PDF dan Google Docs | Lintas area |
| TPL | Template bersama (template gambar CAD, template dokumen) | DWT dan PDF (gambar); Google Docs (dokumen) | Lintas area |
| LIB | Library simbol CAD (kumpulan blok simbol per standar, dipakai saat menggambar) | DXF, DWG, dan PDF | Lintas area |
| HAZ | Tabel HAZOP | PDF dan Excel | PSTF 2 |
| SRS | Safety Requirements Specification / daftar SIF | PDF dan Word | PSTF 2 (SIL opsional) |
| DAT | Lembar data instrumen (ISA-20) | PDF dan Excel | PSTF 2 |
| CAL | Lembar perhitungan sizing | PDF dan Excel | PSTF 2 |
| ILD | Instrument Loop Diagram | PDF dan DWG | PSTF 2 |
| NET | Diagram jaringan sistem kendali | PDF dan DWG | PSTF 2 |
| HMI | Spesifikasi dan tangkapan layar HMI (CODESYS) | PDF | PSTF 2 |
| BOM | Bill of Materials | PDF dan Excel | PSTF 2 |

Kode baru boleh ditambah lewat revisi aturan ini. Kode tidak boleh bentrok dengan kode yang sudah ada.

# 4. Kode Seksi

Tabel 2. Kode seksi

| Kode | Seksi | Area | Status |
| :- | :- | :- | :- |
| REA | Seksi reaktor (P-101A/B, T-101, E-101, R-101, E-102) | Area 1 (area 100) | Dipakai sejak LOG-117 |
| DS1 (usulan) | Seksi distilasi 1 (kolom DME, CSCOL-01) | Area 2 (area 200) | Usulan PM Area 1, menunggu PM Area 2 |
| DS2 (usulan) | Seksi distilasi 2 (kolom pemulihan metanol, CSCOL-02, dan daur ulang) | Area 3 (area 300) | Usulan PM Area 1, menunggu PM Area 3 |
| GEN | Umum / lintas area (aturan, legenda bersama, dokumen satu pabrik) | Semua | Dipakai sejak LOG-117 |

Kode seksi terdiri dari tiga karakter (huruf, boleh diakhiri angka) dan tidak boleh sama dengan kode lain. DS1 dan DS2 diusulkan karena mengikuti nama yang sudah dipakai semua kelompok (Distilasi 1 dan Distilasi 2), urutannya sama dengan nomor area, dan tidak tertukar dengan segmen DME. Contoh bila disetujui: URS-IC-DME-DS1-001 (URS Area 2), PID-IC-DME-DS2-001 (P&ID Area 3). Alternatif berbasis fungsi kolom: DMC (DME column) untuk Area 2 dan MRC (methanol recovery column) untuk Area 3. Keputusan akhir ada pada PM Area 2 dan 3, lalu dicatat di revisi berikut aturan ini.

# 5. Skema Revisi (usulan)

| Tahap | Penanda revisi | Contoh |
| :- | :- | :- |
| Draf kerja dan tinjauan internal sebelum terbit | Huruf A, B, C, dan seterusnya | PFD Rev A sampai Rev E |
| Terbit untuk evaluasi (serahan PSTF) | Angka mulai 0 | URS Rev 0 |
| Perubahan setelah terbit | Angka naik 1, 2, dan seterusnya | Rev 1 |

Ketentuan:

- Setiap revisi dicatat di tabel Revision History (dokumen) atau tabel revisi title block (gambar): penanda, tanggal, uraian, inisial penyusun (BY), pemeriksa (CHK'D), dan penyetuju (APP'D).
- Inisial ditulis inisial orang, bukan nama alat bantu.
- Perubahan editorial yang tidak mengubah isi teknis (misalnya penggantian nomor dokumen) dicatat sebagai catatan pada baris revisi yang berlaku, tanpa menaikkan revisi.
- Penanda revisi lama sebelum aturan ini (IDX Rev D, gambar Rev E, FDS Rev 0.5.4) sudah diganti pada terbitan Rev 0 (LOG-135 sampai LOG-146). Semua dokumen dan gambar Area 1 kini memakai angka (Tabel 3).

Tabel 4. Kode status terbitan (kolom STATUS title block gambar dan baris Versi / status dokumen)

| Kode | Arti | Dipakai untuk |
| :- | :- | :- |
| IFR | Issued for Review | Draf dan revisi huruf yang dikirim untuk tinjauan internal atau dosen |
| IFA | Issued for Approval | Terbitan yang diajukan untuk disetujui Dosen Pembimbing |
| IFC | Issued for Construction | Gambar proyek yang disetujui sebagai dasar konstruksi (PFD, P&ID) |
| IFU | Issued for Use | Dokumen dan berkas pendukung yang disetujui untuk dipakai (URS, FDS, DBS, IDX, EST, BFD, legenda, template, library simbol) |

Kode status ditulis bersama penanda revisi, misalnya "Rev 1 / IFU" pada dokumen atau STATUS IFC pada title block P&ID. Status pendamping di repo (Draft, WIP, Review Internal, Diajukan, ACC Pembimbing, Revisi) adalah status kerja dan tidak menggantikan kode ini.

# 6. Pola Nama Berkas

| Pemakaian | Pola | Contoh |
| :- | :- | :- |
| Lampiran PDF serahan | Ln_NOMOR_RevR[_UKURAN].pdf | A1_URS-IC-DME-REA-001_Rev2.pdf; A4_PID-IC-DME-REA-001_Rev1_A3.pdf |
| Berkas native serahan | Ln_NOMOR_RevR[_UKURAN].ext | A2_FDS-IC-DME-REA-001_Rev1.docx; A3_PFD-IC-DME-REA-001_Rev1_A3.dxf |
| Berkas kerja | NOMOR_Deskripsi_RevR[_UKURAN].ext | LEG-IC-DME-GEN-001_PID_Master_Legend_Rev3.dxf; TPL-IC-DME-GEN-001_Master_Template_Rev3_A3.dwt; LIB-IC-DME-GEN-001_ISO10628_Equipment_Symbols_Rev1.dxf |
| Pratinjau tinjauan | NOMOR_RevR_REVIEW_preview_300dpi.png | PFD-IC-DME-REA-001_RevE_REVIEW_preview_300dpi.png |
| Berkas yang digantikan | nama lama + _preLOGnnn, dipindah ke 99_ARSIP | A3_DME-PFD-001_RevE_A3_preLOG117.pdf |
| Standar eksternal | STD_PENERBIT-NOMOR-TAHUN[-Rtahun]_Judul_Singkat.pdf | STD_ANSI-ISA-5.1-2009_Instrumentation_Symbols_and_Identification.pdf; STD_BS-EN-ISO-10628-2-2012_Graphical_Symbols.pdf |
| Panduan atau bahan rujukan eksternal (bukan standar) | REF_PENERBIT-Topik_Judul_Singkat.pdf | REF_ISAGCA-ISA-IEC-62443_Quick_Start_Guide.pdf |

Ln adalah kode lampiran di Laporan (A1 sampai A7 untuk Lampiran A). Dokumen eksternal tidak diberi nomor proyek: identitasnya tetap nomor dari penerbit (praktik ISO untuk dokumen asal luar). Penerbit, nomor, dan tahun ditulis dengan tanda hubung; tahun penegasan ulang (reaffirmed) ditulis -Rtahun; judul singkat dalam bahasa aslinya, kata dipisah garis bawah. Judul Google Docs diawali nomor dokumen, misalnya "URS-IC-DME-REA-001 ...". Berkas lama tidak dihapus; berkas dipindah ke folder 99_ARSIP dengan catatan pengganti di kolom deskripsi.

# 7. Pemetaan Nomor Lama Area 1

Tabel 3. Nomor lama dan nomor baru (diterapkan LOG-117, LOG-118, LOG-120, dan LOG-122, 19-20 Desember 2026; kolom revisi berlaku per LOG-148, 21 Desember 2026)

| Nomor lama | Nomor baru | Revisi berlaku | Keterangan |
| :- | :- | :- | :- |
| FDS-IC-DME-2026-001 | FDS-IC-DME-REA-001 | Rev 1 (IFU) | Nomor diganti pada Rev 0.5.4 (catatan editorial); Rev 0 LOG-141, Rev 1 LOG-148 |
| DME-PFD-001 | PFD-IC-DME-REA-001 | Rev 1 (IFC) | Nomor lama ditulis di tabel REFERENCE DWG sebagai FORMER DWG NO. |
| DME-PID-002 | PID-IC-DME-REA-001 | Rev 1 (IFC) | Idem |
| DME-BFD-001 | BFD-IC-DME-REA-001 | Rev 1 (IFU) | Idem |
| INST-IDX-DME-001 | IDX-IC-DME-REA-001 | Rev 2 (IFU) | Nomor di Google Sheets Instrument Index diganti |
| DME-LEG-001 | LEG-IC-DME-GEN-001 | Rev 3 (IFU) | Legenda bersama Area 1-3; nomor diganti di title block legenda dan di tabel REFERENCE DWG PFD/P&ID (LOG-118) |
| DME_Master_Template | TPL-IC-DME-GEN-001 | Rev 3 (IFU) | Template gambar A3 bersama Area 1-3 (LOG-119/120); berkas TPL-IC-DME-GEN-001_Master_Template_Rev3_A3 (.dwt, .dwg, .dxf, .pdf); nomor diganti di tabel REFERENCE DWG PFD, P&ID, dan legenda |
| ISO10628_Equipment | LIB-IC-DME-GEN-001 | Rev 1 (IFU) | Simbol peralatan BS EN ISO 10628-2:2012; berkas LIB-IC-DME-GEN-001_ISO10628_Equipment_Symbols_Rev1 (.dxf, .dwg, .pdf) |
| ISA51_Instruments | LIB-IC-DME-GEN-002 | Rev 1 (IFU) | Simbol instrumen ANSI/ISA-5.1; nama berkas LIB-IC-DME-GEN-002_ISA51_Instrument_Symbols_Rev1 |
| ISA52_LogicGates | LIB-IC-DME-GEN-003 | Rev 1 (IFU) | Simbol logika biner ISA-5.2; nama berkas LIB-IC-DME-GEN-003_ISA52_Logic_Symbols_Rev1 |
| ISA54_LoopDiagrams | LIB-IC-DME-GEN-004 | Rev 1 (IFU) | Elemen loop diagram ISA-5.4; nama berkas LIB-IC-DME-GEN-004_ISA54_Loop_Diagram_Elements_Rev1 |
| APIRP551_Hookup | LIB-IC-DME-GEN-005 | Rev 1 (IFU) | Detail hook-up API RP 551; nama berkas LIB-IC-DME-GEN-005_APIRP551_Hookup_Details_Rev1 |
| ISA101_HMI | LIB-IC-DME-GEN-006 | Rev 1 (IFU) | Elemen HMI ANSI/ISA-101.01; nama berkas LIB-IC-DME-GEN-006_ISA101_HMI_Elements_Rev1 |
| ISA62443_Security | LIB-IC-DME-GEN-007 | Rev 1 (IFU) | Elemen zona dan conduit ISA/IEC 62443; nama berkas LIB-IC-DME-GEN-007_ISA62443_Zone_Conduit_Elements_Rev1 |
| URS-IC-DME-REA-001 | Tetap | Rev 2 (IFU) | Sudah sesuai pola |
| EST-IC-DME-REA-001 | Tetap | Rev 2 (IFU) | Sudah sesuai pola |
| DBS-IC-DME-REA-001 | Tetap | Rev 2 (IFU) | Sudah sesuai pola |

# 8. Pengecualian dan Hal yang Belum Diputuskan

| Nomor | Status | Alasan / tindak lanjut |
| :- | :- | :- |
| KAK-IC-DME-2026-001 | Tidak diubah | Nomor RFP dari pemberi tugas, bukan dokumen proyek |
| Standar dan panduan eksternal (ISO, ISA, API, ISAGCA) | Nomor penerbit tetap | Nama berkas memakai pola STD_ / REF_ (Bagian 6); 10 PDF rujukan library simbol diganti namanya (LOG-121) |
| Library simbol DXF (tujuh berkas di 03_CAD_DWG/symbol_libraries) | Diberi nomor LIB-IC-DME-GEN-001 sampai 007 (Rev E, Tabel 3) | Ketujuh library sudah memakai nama baru (Rev 1, IFU); berkas lama sudah dipindah ke 99_ARSIP |
| DME-LEG-001 | Diganti (LOG-118) | Legenda bersama Area 1-3 menjadi LEG-IC-DME-GEN-001 (Rev 3 berlaku, Tabel 3) |
| DME-PFD-004 dan nomor lama di catatan sejarah | Tidak diubah | Rujukan sejarah (Bab 3 Laporan, LOG, MoM, logbook) dibiarkan sesuai aslinya |
| TEMPLATE_Dokumen_Terkendali_PSTF_DME (Google Docs) | Belum diberi nomor | Dapat menjadi TPL-IC-DME-GEN-002 bila PM setuju |
| Kode seksi Area 2 dan 3 | Usulan | DS1 dan DS2 diusulkan PM Area 1, menunggu konfirmasi PM Area 2 dan 3 (Tabel 2) |

# 9. Penerapan

- Dokumen dan gambar baru memakai pola ini sejak terbit pertama.
- Dokumen yang sudah ada diganti nomornya tanpa menaikkan revisi, dengan catatan editorial (dokumen) atau baris FORMER DWG NO. (gambar).
- Setelah nomor diganti, perbarui rujukan silang di dokumen lain, Instrument Index, Laporan, daftar isi serahan, dan Matrix Kelengkapan Dokumen dalam satu putaran kerja.
- Aturan ini berlaku penuh setelah disetujui PM Area 1-3 dan Dosen Pembimbing (Rev 0).
