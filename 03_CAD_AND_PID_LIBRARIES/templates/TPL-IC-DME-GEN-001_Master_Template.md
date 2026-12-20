---
id: "CAD-TPL-DME-001"
title: "Template Baku Gambar Teknik AutoCAD P&ID dan PFD"
category: "CAD Standards"
standard: "ISO 5457 (ukuran lembar) / ISO 7200 (title block) / ISA-5.1"
target_files: []
external_files:
  - path: "DRIVE_ROOT/03_CAD_DWG/templates/TPL-IC-DME-GEN-001_Master_Template_Rev3_A3.dwt"
    sha256_prefix: "57821eef1d9f1065"
    size_kb: 254
  - path: "DRIVE_ROOT/03_CAD_DWG/templates/TPL-IC-DME-GEN-001_Master_Template_Rev3_A3.dwg"
    sha256_prefix: "aedbefb3cc9f9c64"
    size_kb: 246
  - path: "DRIVE_ROOT/03_CAD_DWG/templates/TPL-IC-DME-GEN-001_Master_Template_Rev3_A3.dxf"
    sha256_prefix: "b2f697bedccd038b"
    size_kb: 1480
  - path: "DRIVE_ROOT/03_CAD_DWG/templates/TPL-IC-DME-GEN-001_Master_Template_Rev3_A3.pdf"
    sha256_prefix: "e5934543df21fc86"
    size_kb: 135
generated_by: "CAPSTONE_DME_AREA1/03_CAD_DWG/_backup/build_template_Rev1_2026-12-19.py + build_template_Rev2_2026-12-20.py + acad_save_template_Rev2_2026-12-20.py + build_template_Rev3_2026-12-21.py"
source_data: ["PFD-IC-DME-REA-001 Rev E (title block awal)", "LEG-IC-DME-GEN-001 Rev 3 dan LIB-IC-DME-GEN-001/002 Rev 1 (REFERENCE DWG, LOG-148)", "PRO-IC-DME-GEN-001 Rev C (kode jenis TPL, LOG-120)", "PRO-IC-DME-GEN-001 Rev E (kode jenis LIB, LOG-122)", "PRO-IC-DME-GEN-001 Rev F (kode status IFR/IFA/IFC/IFU, LOG-148)"]
author: "Jonathan Pangihutan Michael Siahaan (PIC)"
reviewer: "Thomas Oka Pratama, S.T., M.Eng. (Dosen Pembimbing)"
status: "ACC Pembimbing"
review_evidence: "Keputusan revisi audit LOG-147 disetujui PM dan Dosen Pembimbing (LOG-148, 21-12-2026)"
google_ref: ""
last_updated: "2026-12-21"
tags: ["AutoCAD", "Template", "Title Block"]
---

# Panduan Penggunaan: TPL-IC-DME-GEN-001 Master Template A3

> **Nomor dokumen (LOG-120, 19-12-2026):** template diberi nomor sesuai PRO-IC-DME-GEN-001 Rev C: **TPL-IC-DME-GEN-001** (kode jenis TPL = template, seksi GEN = umum Area 1-3). Nama lama `DME_Master_Template` / `DME_Master_Template_Rev1` tidak dipakai lagi. Isi template sama dengan Rev 1 LOG-119; hanya teks REFERENCE DWG di template (TPL-IC-DME-GEN-001, LEG-IC-DME-GEN-001) yang ikut diganti. Rujukan di PFD/P&ID Rev E dan legenda bersama juga diganti (editorial, tanpa naik revisi).

> 📁 **Lokasi file:** sejak Fase 1.5 (LOG-004), file biner template disimpan di Google Drive (`DRIVE_ROOT/03_CAD_DWG/templates/`), bukan di Git. Companion ini tetap di repo sebagai dokumentasi. Hash di frontmatter dipakai untuk memastikan versi file yang dipakai sama.

> **Rev 3 (LOG-148, 21-12-2026), berlaku, IFU:** hasil audit lintas dokumen LOG-147. Baris REFERENCE DWG template diperbarui: LEG-IC-DME-GEN-001 **REV 3**, TPL-IC-DME-GEN-001 **REV 3**, LIB-IC-DME-GEN-001 "ISO 10628 EQUIPMENT & PIPING **REV 1**", LIB-IC-DME-GEN-002 "ISA-5.1-2024 INSTRUMENT SYMBOLS **REV 1**". Kotak REV = 3, STATUS = IFU. Lineweight, layer, geometri dan tata letak sama dengan Rev 2. Skrip `CAPSTONE_DME_AREA1\03_CAD_DWG\_backup\build_template_Rev3_2026-12-21.py`. DXF yang disimpan adalah DXF ezdxf (tanpa purge AutoCAD), karena DXF hasil purge AutoCAD menghilangkan linetype ISA yang dipakai gambar turunan. Gambar yang memakai Rev 3: PFD/P&ID/BFD Rev 1, LEG Rev 3, LIB Rev 1.
> **Rev 2 (LOG-123, 20-12-2026):** plot AutoCAD Rev 1 terlihat jauh lebih tebal daripada PDF PFD/P&ID. Penyebabnya, setiap teks membawa lineweight entitas 0,35-0,90 mm (naik mengikuti tinggi huruf), warisan skrip build PFD. PDF PFD/P&ID dirender Python (ezdxf, `lineweight_scaling=0.6`) yang mengabaikan lineweight teks, sedangkan AutoCAD mencetak goresan huruf SHX `txt.shx` setebal lineweight entitasnya. Logo UGM (2.344 hatch) juga ikut dicetak dengan tepi 0,25 mm. Perbaikan Rev 2: teks tinggi >= 2,4 mm = 0,25 mm, teks lain = 0,18 mm; hatch logo = 0,00 mm; semua layer diberi lineweight eksplisit (Bagian 3); rujukan library diganti nomor LIB-IC-DME-GEN-001/002 (PRO Rev E); `$LWDISPLAY` = 1. Geometri, teks, dan tata letak lain tidak berubah. PFD/P&ID Rev E tidak diubah.
> **Rev 1 (LOG-119, 19-12-2026):** template disusun ulang dari kop gambar PFD-IC-DME-REA-001 Rev E, yang dinilai PM lebih rapi daripada Rev 0. File `.dwt` dan `.dwg` disimpan langsung oleh AutoCAD 2027 (format 2018), PDF diplot AutoCAD (DWG To PDF, ISO full bleed A3 landscape, monochrome.ctb). Rev 0 (`DME_Master_Template.dwt/.dxf`, 2 lembar PFD sheet 1/2) tidak dipakai lagi.

## 1. Format Lembar & Etiket
- Format **A3 landscape** (420 × 297 mm), bingkai dengan zona kolom 1–12 dan baris A–H yang seragam di keempat sisi. Plot: *DWG To PDF.pc3*, *ISO full bleed A3 (420 × 297 mm)*, *Extents*, *Fit*, terpusat.
- Title block (kanan bawah): CLIENT (logo UGM, Departemen Teknik Nuklir & Teknik Fisika, Fakultas Teknik, UGM), PROJECT TITLE, TITLE + subjudul, CONSULTANT (`KELOMPOK - n DME`), lalu baris SCALE / DRAWING NO. / REV. / SHEETS / SIZE / STATUS.
- Tabel kiri bawah: NOTES (catatan 1–4 umum, catatan 5 khusus gambar), REFERENCE DWG NO./TITLE (empat rujukan bersama sudah terisi: LEG-IC-DME-GEN-001, TPL-IC-DME-GEN-001, LIB-IC-DME-GEN-001 library ISO 10628, LIB-IC-DME-GEN-002 library ISA-5.1), dan tabel revisi 7 baris REV / DATE / DESCRIPTION / BY / CHK'D / APP'D / CHK'D / APP'D.
- Panduan Capstone mewajibkan lampiran cetak biru **A3 lipat** pada laporan PSTF 1 dan PSTF 2. Format A1 belum dibuat.

## 2. Cara Mengisi
| Kolom | Isi | Contoh Area 1 |
| :--- | :--- | :--- |
| DRAWING NO. | `JENIS-IC-DME-SEKSI-NNN` sesuai PRO-IC-DME-GEN-001 (placeholder `XXX-IC-DME-SSS-NNN`) | PFD-IC-DME-REA-001 |
| REV. | Huruf untuk draf (A, B, …), angka mulai 0 setelah terbit (PRO-IC-DME-GEN-001) | 1 |
| STATUS | IFR (Issued For Review, revisi huruf/draf) / IFA (Issued For Approval) / IFC (Issued For Construction, gambar proyek untuk konstruksi) / IFU (Issued For Use, dokumen pendukung yang sudah disetujui, mis. library simbol dan template) — keputusan PM 20-12-26 (LOG-132) | IFC (PFD/P&ID Rev 1); IFU (BFD Rev 1, LEG Rev 3, TPL Rev 3, LIB Rev 1) |
| Tabel revisi | Satu baris per revisi, dari bawah ke atas. BY = penyusun, pasangan CHK'D/APP'D pertama = PM/pemeriksa tim, pasangan kedua = dosen (dikosongkan sampai diparaf) | 1 · 21-12-26 · … · IH · RG · RG · OK · OK |
| REFERENCE DWG NO. | Empat rujukan bersama tetap; tambahkan gambar terkait (mis. PFD ↔ P&ID) dan FORMER DWG NO. bila nomor diganti | PID-IC-DME-REA-001 |
| CONSULTANT | Nomor kelompok area | KELOMPOK - 1 DME |

## 3. Struktur Layer (Rev 2)
Semua layer berwarna 7 dan diplot monokrom; pembeda garis adalah lineweight dan linetype. Sejak Rev 2 semua lineweight ditulis eksplisit (tidak ada lagi "default"), supaya hasil plot tidak bergantung pada pengaturan LWDEFAULT di komputer masing-masing. Kolom "Rev 1" untuk pembanding; PFD/P&ID Rev E masih memakai nilai Rev 1.

| Layer | Lineweight Rev 2 | Rev 1 | Linetype | Isi |
| :--- | :--- | :--- | :--- | :--- |
| `00_BORDER`, `01_TITLE_BLOCK` | 0,25 mm | default | Continuous | Bingkai, zona, title block |
| `02_PROCESS_MAJOR` | 0,35 mm | 0,50 | Continuous | Jalur proses utama |
| `03_PROCESS_MINOR` | 0,25 mm | 0,25 | Continuous | Jalur proses sekunder |
| `04_EQUIPMENT` | 0,50 mm | 0,70 | Continuous | Peralatan |
| `05_INST_BUBBLE` | 0,25 mm | 0,25 | Continuous | Balon instrumen |
| `06_INST_ELEC_SIG` | 0,18 mm | 0,18 | `ISA_ELECTRIC` | Sinyal elektrik |
| `07_INST_PNEUM_SIG` | 0,18 mm | default | `ISA_PNEUMATIC` | Sinyal pneumatik |
| `08_TEXT_MAJOR` / `09_TEXT_MINOR` | 0,25 / 0,18 mm | 0,25 / 0,13 | Continuous | Teks |
| `11_SIS_SAFETY` | 0,25 mm | 0,25 | Continuous | Loop SIS |
| `15_VALVES_FITTINGS` | 0,25 mm | default | Continuous | Katup dan fitting |
| `16_UTILITY_LINES` | 0,25 mm | 0,25 | Continuous | Jalur utilitas |
| `10_DIMENSION`, `12_HMI_ISA101`, `13_CYBER_62443`, `14_PANEL_GRID` (warna 251) | 0,18 mm | default | Continuous | Cadangan |
| `SYM_THICK` / `SYM_THIN` / `SYM_DASH` | 0,50 / 0,25 / 0,25 mm | default | Continuous / DASHDOT | Layer bawaan library simbol |

Teks di title block tetap di layer `01_TITLE_BLOCK` dengan lineweight entitas: 0,25 mm untuk teks setinggi 2,4 mm ke atas (DRAWING TITLE, NOTES, nama kelompok), 0,18 mm untuk yang lain. Jangan memberi lineweight tebal pada teks SHX: AutoCAD mencetak goresan hurufnya setebal lineweight, jadi teks akan tampak bold. Logo UGM (blok `UGM_LOGO`, hatch solid) memakai lineweight 0,00 mm.
Gaya teks: `STANDARD` = `txt.shx`, faktor lebar 0,85.

## 4. Catatan Teknis
- Linetype `ISA_ELECTRIC`, `ISA_FIELDBUS`, `ISA_SOFTWARE`, dan `TRACE_STEAM` warisan Rev 0 (DXF R12) tidak punya kode 74 setelah setiap kode 49, sehingga AutoCAD menolak seluruh DXF (*Missing group code 49 in complex linetype*). Rev 1 sudah diperbaiki; DXF PFD/P&ID Rev E di Drive juga diganti dengan versi yang sudah diperbaiki (isi gambar sama, LOG-119).
- Definisi linetype lengkap ada di `acad_dme.lin` (lihat `acad_dme.md`).

## 5. Riwayat Berkas
- File duplikat `DME_Master_Template.dwg`, `Engineering_Drawing_Template.dwg`, dan `Engineering_Drawing_Template.dxf` (byte-identik dengan `.dwt`/`.dxf` Rev 0) dihapus pada Fase 1.5. Salinan lengkap riwayat lama ada di bundle backup `dme-capstone-master_BACKUP_2026-11-03_pre-phase1.5.bundle`.
- Rev 0 (`DME_Master_Template.dwt` sha256 `1fa985b0a0d5880d`, `.dxf` `7a49c015b20fa633`) disimpan lokal di `templates/_arsip_Rev0_preLOG119/`; salinan Drive menunggu dipindah PM ke 99_ARSIP.
- Salinan `DME_Master_Template_Rev1.*` (LOG-119) disimpan lokal di `templates/_arsip_Rev1_preLOG120/`; di Drive sudah dipindah ke 99_ARSIP dengan akhiran `_preLOG120`.
- `TPL-IC-DME-GEN-001_Master_Template_Rev1_A3.*` (LOG-120) disimpan lokal di `templates/_arsip_Rev1_preLOG123/`; di Drive dipindah ke 99_ARSIP dengan akhiran `_preLOG123`.
- `TPL-IC-DME-GEN-001_Master_Template_Rev2_A3.*` (LOG-123) disimpan lokal di `templates/_arsip/`; di Drive dipindah ke 99_ARSIP dengan akhiran `_preLOG148`.

## 6. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Antigravity (AI) | Draf awal. |
| 0.2 | 2026-11-03 | Claude Code (AI) | Status → WIP; file biner dipindah ke Drive; duplikat dihapus (LOG-004). |
| 0.3 | 2026-12-19 | Claude Code (Rakai) | Template Rev 1 dari kop gambar PFD Rev E, disimpan .dwt/.dwg lewat AutoCAD 2027; tabel layer disesuaikan dengan file sebenarnya; perbaikan linetype (LOG-119). |
| 0.4 | 2026-12-19 | Claude Code (Rakai) | Template diberi nomor TPL-IC-DME-GEN-001 (PRO Rev C); companion diganti nama dari `DME_Master_Template.md`; hash berkas baru (LOG-120). |
| 0.5 | 2026-12-20 | Claude Code (Rakai) | Template Rev 2: lineweight teks 0,18/0,25 mm (sebelumnya 0,35-0,90), logo 0,00 mm, lineweight layer eksplisit, rujukan LIB-IC-DME-GEN-001/002; Rev 1 diarsip `_preLOG123` (LOG-123). |
| 0.6 | 2026-12-20 | Claude Code (Rakai) | Kode STATUS ditetapkan empat: IFR / IFA / IFC / **IFU** (keputusan PM); library LIB-IC-DME-GEN-001…007 Rev 0 memakai IFU. Berkas template .dwt/.dxf tidak berubah (LOG-132). |
| 1.0 | 2026-12-21 | Claude Code (Rakai) | Template **Rev 3 (IFU)**: REFERENCE DWG ke LEG Rev 3 / TPL Rev 3 / LIB-001 dan LIB-002 Rev 1, REV 3; status companion ACC Pembimbing; external_files Rev 3; Rev 2 diarsip `_preLOG148` (LOG-148). |
