---
id: "CAD-TPL-DME-001"
title: "Template Baku Gambar Teknik AutoCAD P&ID dan PFD"
category: "CAD Standards"
standard: "ISO 5457 (ukuran lembar) / ISO 7200 (title block) / ISA-5.1"
target_files: []
external_files:
  - path: "DRIVE_ROOT/03_CAD_DWG/templates/TPL-IC-DME-GEN-001_Master_Template_Rev1_A3.dwt"
    sha256_prefix: "5ac3bce70da5b3ca"
    size_kb: 254
  - path: "DRIVE_ROOT/03_CAD_DWG/templates/TPL-IC-DME-GEN-001_Master_Template_Rev1_A3.dwg"
    sha256_prefix: "c7523e60cde434e9"
    size_kb: 246
  - path: "DRIVE_ROOT/03_CAD_DWG/templates/TPL-IC-DME-GEN-001_Master_Template_Rev1_A3.dxf"
    sha256_prefix: "4c4e5622f2749e06"
    size_kb: 1462
  - path: "DRIVE_ROOT/03_CAD_DWG/templates/TPL-IC-DME-GEN-001_Master_Template_Rev1_A3.pdf"
    sha256_prefix: "d207e31811c9c34e"
    size_kb: 135
generated_by: "CAPSTONE_DME_AREA1/03_CAD_DWG/_backup/build_template_Rev1_2026-12-19.py + acad_save_template_2026-12-19.py"
source_data: ["PFD-IC-DME-REA-001 Rev E (title block)", "PRO-IC-DME-GEN-001 Rev C (kode jenis TPL, LOG-120)"]
author: "Jonathan Pangihutan Michael Siahaan (PIC)"
reviewer: ""
status: "WIP"
review_evidence: ""
google_ref: ""
last_updated: "2026-12-19"
tags: ["AutoCAD", "Template", "Title Block"]
---

# Panduan Penggunaan: TPL-IC-DME-GEN-001 Master Template A3

> **Nomor dokumen (LOG-120, 19-12-2026):** template diberi nomor sesuai PRO-IC-DME-GEN-001 Rev C: **TPL-IC-DME-GEN-001** (kode jenis TPL = template, seksi GEN = umum Area 1-3). Nama lama `DME_Master_Template` / `DME_Master_Template_Rev1` tidak dipakai lagi. Isi template sama dengan Rev 1 LOG-119; hanya teks REFERENCE DWG di template (TPL-IC-DME-GEN-001, LEG-IC-DME-GEN-001) yang ikut diganti. Rujukan di PFD/P&ID Rev E dan legenda bersama juga diganti (editorial, tanpa naik revisi).

> 📁 **Lokasi file:** sejak Fase 1.5 (LOG-004), file biner template disimpan di Google Drive (`DRIVE_ROOT/03_CAD_DWG/templates/`), bukan di Git. Companion ini tetap di repo sebagai dokumentasi. Hash di frontmatter dipakai untuk memastikan versi file yang dipakai sama.

> **Rev 1 (LOG-119, 19-12-2026):** template disusun ulang dari kop gambar PFD-IC-DME-REA-001 Rev E, yang dinilai PM lebih rapi daripada Rev 0. File `.dwt` dan `.dwg` disimpan langsung oleh AutoCAD 2027 (format 2018), PDF diplot AutoCAD (DWG To PDF, ISO full bleed A3 landscape, monochrome.ctb). Rev 0 (`DME_Master_Template.dwt/.dxf`, 2 lembar PFD sheet 1/2) tidak dipakai lagi.

## 1. Format Lembar & Etiket
- Format **A3 landscape** (420 × 297 mm), bingkai dengan zona kolom 1–12 dan baris A–H yang seragam di keempat sisi. Plot: *DWG To PDF.pc3*, *ISO full bleed A3 (420 × 297 mm)*, *Extents*, *Fit*, terpusat.
- Title block (kanan bawah): CLIENT (logo UGM, Departemen Teknik Nuklir & Teknik Fisika, Fakultas Teknik, UGM), PROJECT TITLE, TITLE + subjudul, CONSULTANT (`KELOMPOK - n DME`), lalu baris SCALE / DRAWING NO. / REV. / SHEETS / SIZE / STATUS.
- Tabel kiri bawah: NOTES (catatan 1–4 umum, catatan 5 khusus gambar), REFERENCE DWG NO./TITLE (empat rujukan bersama sudah terisi: LEG-IC-DME-GEN-001, TPL-IC-DME-GEN-001, ISO10628_Equipment, ISA51_Instruments), dan tabel revisi 7 baris REV / DATE / DESCRIPTION / BY / CHK'D / APP'D / CHK'D / APP'D.
- Panduan Capstone mewajibkan lampiran cetak biru **A3 lipat** pada laporan PSTF 1 dan PSTF 2. Format A1 belum dibuat.

## 2. Cara Mengisi
| Kolom | Isi | Contoh Area 1 |
| :--- | :--- | :--- |
| DRAWING NO. | `JENIS-IC-DME-SEKSI-NNN` sesuai PRO-IC-DME-GEN-001 (placeholder `XXX-IC-DME-SSS-NNN`) | PFD-IC-DME-REA-001 |
| REV. | Huruf revisi gambar; kosong (`-`) sebelum terbit pertama | E |
| STATUS | IFR / IFA / IFC | IFR |
| Tabel revisi | Satu baris per revisi, dari bawah ke atas. BY = penyusun, pasangan CHK'D/APP'D pertama = PM/pemeriksa tim, pasangan kedua = dosen (dikosongkan sampai diparaf) | E · 13-12-26 · … · IH · RG · RG |
| REFERENCE DWG NO. | Empat rujukan bersama tetap; tambahkan gambar terkait (mis. PFD ↔ P&ID) dan FORMER DWG NO. bila nomor diganti | PID-IC-DME-REA-001 |
| CONSULTANT | Nomor kelompok area | KELOMPOK - 1 DME |

## 3. Struktur Layer (Rev 1, sama dengan PFD/P&ID Rev E)
Semua layer berwarna 7 dan diplot monokrom; pembeda garis adalah lineweight dan linetype.

| Layer | Lineweight | Linetype | Isi |
| :--- | :--- | :--- | :--- |
| `00_BORDER`, `01_TITLE_BLOCK` | default | Continuous | Bingkai, zona, title block |
| `02_PROCESS_MAJOR` | 0,50 mm | Continuous | Jalur proses utama |
| `03_PROCESS_MINOR` | 0,25 mm | Continuous | Jalur proses sekunder |
| `04_EQUIPMENT` | 0,70 mm | Continuous | Peralatan |
| `05_INST_BUBBLE` | 0,25 mm | Continuous | Balon instrumen |
| `06_INST_ELEC_SIG` | 0,18 mm | `ISA_ELECTRIC` | Sinyal elektrik |
| `07_INST_PNEUM_SIG` | default | `ISA_PNEUMATIC` | Sinyal pneumatik |
| `08_TEXT_MAJOR` / `09_TEXT_MINOR` | 0,25 / 0,13 mm | Continuous | Teks |
| `11_SIS_SAFETY` | 0,25 mm | Continuous | Loop SIS |
| `15_VALVES_FITTINGS` | default | Continuous | Katup dan fitting |
| `16_UTILITY_LINES` | 0,25 mm | Continuous | Jalur utilitas |
| `10_DIMENSION`, `12_HMI_ISA101`, `13_CYBER_62443`, `14_PANEL_GRID` (warna 251) | default | Continuous | Cadangan |

Gaya teks: `STANDARD` = `txt.shx`, faktor lebar 0,85.

## 4. Catatan Teknis
- Linetype `ISA_ELECTRIC`, `ISA_FIELDBUS`, `ISA_SOFTWARE`, dan `TRACE_STEAM` warisan Rev 0 (DXF R12) tidak punya kode 74 setelah setiap kode 49, sehingga AutoCAD menolak seluruh DXF (*Missing group code 49 in complex linetype*). Rev 1 sudah diperbaiki; DXF PFD/P&ID Rev E di Drive juga diganti dengan versi yang sudah diperbaiki (isi gambar sama, LOG-119).
- Definisi linetype lengkap ada di `acad_dme.lin` (lihat `acad_dme.md`).

## 5. Riwayat Berkas
- File duplikat `DME_Master_Template.dwg`, `Engineering_Drawing_Template.dwg`, dan `Engineering_Drawing_Template.dxf` (byte-identik dengan `.dwt`/`.dxf` Rev 0) dihapus pada Fase 1.5. Salinan lengkap riwayat lama ada di bundle backup `dme-capstone-master_BACKUP_2026-11-03_pre-phase1.5.bundle`.
- Rev 0 (`DME_Master_Template.dwt` sha256 `1fa985b0a0d5880d`, `.dxf` `7a49c015b20fa633`) disimpan lokal di `templates/_arsip_Rev0_preLOG119/`; salinan Drive menunggu dipindah PM ke 99_ARSIP.
- Salinan `DME_Master_Template_Rev1.*` (LOG-119) disimpan lokal di `templates/_arsip_Rev1_preLOG120/`; di Drive sudah dipindah ke 99_ARSIP dengan akhiran `_preLOG120`.

## 6. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Antigravity (AI) | Draf awal. |
| 0.2 | 2026-11-03 | Claude Code (AI) | Status → WIP; file biner dipindah ke Drive; duplikat dihapus (LOG-004). |
| 0.3 | 2026-12-19 | Claude Code (Rakai) | Template Rev 1 dari kop gambar PFD Rev E, disimpan .dwt/.dwg lewat AutoCAD 2027; tabel layer disesuaikan dengan file sebenarnya; perbaikan linetype (LOG-119). |
| 0.4 | 2026-12-19 | Claude Code (Rakai) | Template diberi nomor TPL-IC-DME-GEN-001 (PRO Rev C); companion diganti nama dari `DME_Master_Template.md`; hash berkas baru (LOG-120). |
