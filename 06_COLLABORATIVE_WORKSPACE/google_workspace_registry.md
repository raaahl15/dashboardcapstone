---
id: "GWS-REGISTRY-001"
title: "Registry Google Workspace (Drive, Sheets, Docs) Proyek DME Area 1"
category: "Collaborative Workspace"
standard: ""
target_files:
  - "google_workspace_registry.json"
generated_by: ""
source_data:
  - "Konektor Google Drive claude.ai (akun pribadi PM), diverifikasi 2026-11-03 (LOG-010)"
author: "Claude Code (AI)"
reviewer: "Rahul Ghulam Hidayatulloh"
status: "WIP"
review_evidence: ""
google_ref: "https://drive.google.com/drive/folders/1aV2msrsmDPdYxKelZ3UlncmAsO6kmKod"
last_updated: "2026-12-19"
tags: ["Google Workspace", "Registry", "Drive", "Sheets", "Docs"]
---

# Registry Google Workspace

Daftar ID dan URL folder Drive serta dokumen Google (Sheets/Docs) proyek. File ini dibaca cockpit (modul 10 Google Workspace Hub, Fase 4) dan skrip sinkronisasi (`pull_sheets`, Fase 2).

## 1. Aturan
- **Pemilik semua file**: akun Google pribadi PM (Blueprint §3.3). Tim diberi akses Editor, dosen Commenter/Viewer, lewat Share ke email UGM.
- **Pembagian kerja** (LOG-008): Antigravity mengelola folder & file biner di Drive; Claude Code mengelola isi Sheets/Docs dan memperbarui registry ini.
- **ID tidak berubah saat file dipindah** antar folder Drive. Setelah Antigravity membuat folder target (`folders_pending`), dokumen cukup dipindah; ID dan URL di registry tetap berlaku. Tambahkan ID folder baru ke `drive.folders`.
- Registry hanya berisi ID dan URL. Tidak boleh ada token, kunci API, atau kredensial.

## 2. Isi Saat Ini (2026-11-03)
| Key | Jenis | Judul | Folder target | Status |
| :--- | :--- | :--- | :--- | :--- |
| `instrument_index` | Sheets | Master Instrument Index & IO List DME Area 1 | `04_INSTRUMENT_INDEX_SHEETS` | Draft, data PLACEHOLDER |
| `fds` | Docs | FDS-IC-DME-REA-001 (dulu FDS-IC-DME-2026-001) | `06_LIVING_REPORTS_GDOCS` | Draft, isi PLACEHOLDER |
| `laporan_pstf1` | Docs | Laporan PSTF 1 FEED (Draf) | `06_LIVING_REPORTS_GDOCS` | Draft, kerangka |

Ketiga dokumen sudah berada di folder targetnya (dipindah Antigravity, LOG-011). Seluruh 7 folder Blueprint §3.3 tercatat di `drive.folders`; `folders_pending` kosong.

**Gambar teknik (LOG-106, 2026-12-13):** revisi terkini PFD DME-PFD-001 dan Draf P&ID DME-PID-002 adalah **Rev E** (PDF, DXF dan PNG review 300 dpi di `03_CAD_DWG`). Rev A/B/C/D tetap tercatat sebagai `archived: true` dan tidak dihapus. Batas alarm TT-101 di catatan WO-031 = 240/360/400 °C (L 240 disetujui dosen PSTF 1 13 Des 2026, LOG-099).

**Nomor diseragamkan (LOG-117, 2026-12-19):** sesuai aturan PRO-IC-DME-GEN-001 (pola JENIS-IC-DME-SEKSI-NNN, Google Docs + PDF di `00_CORE_GUIDELINES`), DME-PFD-001 menjadi PFD-IC-DME-REA-001, DME-PID-002 menjadi PID-IC-DME-REA-001, DME-BFD-001 menjadi BFD-IC-DME-REA-001, FDS-IC-DME-2026-001 menjadi FDS-IC-DME-REA-001, INST-IDX-DME-001 menjadi IDX-IC-DME-REA-001. Gambar tetap Rev E (nomor lama di tabel REFERENCE DWG sebagai FORMER DWG NO.). Berkas lama diberi akhiran `_preLOG117` dan dipindah ke `99_ARSIP` (entri `archived: true`); entri pengganti berakhiran `_log117`.

**Rev E disetujui PM (LOG-107, 2026-12-13):** PNG review PFD/P&ID Rev E, BFD draf dan salinan logo UGM (`logoUGM_laporan_PSTF1.png`, folder `06_LIVING_REPORTS_GDOCS`) dibagikan "siapa saja dengan tautan" (pembaca) atas izin PM, karena Google Docs hanya bisa menyisipkan gambar dari URL publik. Keempat gambar sudah tertanam di Laporan PSTF 1 (sampul, Gambar 3.1, 3.2, A.1). FDS master naik ke Rev 0.5.4 (konfirmasi Area 3 untuk S-114).

**Lampiran dokumen terkendali (LOG-109, 2026-12-13):** sesuai arahan Dosen Koordinator P13, lampiran Laporan berupa dokumen terkendali. Folder `07_FINAL_DELIVERABLES_PDF/LAMPIRAN_DOKUMEN_TERKENDALI_PSTF1` memuat URS, FDS, Instrument Index dan Estimasi CAPEX-OPEX (Google Docs + PDF). PFD/P&ID Rev E tetap di `03_CAD_DWG` (title block A3). Semua tercantum di Lampiran C Laporan. Master data tetap: FDS Google Docs, Instrument Index Google Sheets, Laporan Bab 1.3/Bab 4.

Entri Sheets yang disinkron ke repo juga punya `sync_tab`, `key_column`, dan `required_columns`, yang dipakai `tools/sync/pull_sheets.js` untuk validasi.

## 3. Skema
- `drive.root`, `drive.folders[]`: `{key, title, id, url}`.
- `drive.folders_pending[]`: nama folder Blueprint §3.3 yang belum ada di Drive.
- `drive.files[]`: file biner penting di Drive (P&ID DXF, standar PDF) dengan `key`, `title`, `id`, `url`, `folder`, `note` (LOG-038). Sejak LOG-090 ada juga `group` (dikelompokkan di cockpit sesuai urutan `drive.file_groups`) dan `archived: true` untuk revisi lama.
- `documents[].tab_links[]`: `{title, url}` link langsung ke tab Google Docs (laporan PSTF 1 per bab, LOG-088/090).
- `documents[]`: `{key, type (sheets|docs|slides), title, doc_no, id, url, target_folder, pic, status, data_status}`, ditambah `repo_snapshot` + `sync_direction` untuk Sheets yang disalin ke CSV, atau `repo_companion` untuk Docs yang punya companion di repo.

## 4. SOP Pembaruan
1. Buat atau pindahkan dokumen di Drive.
2. Perbarui entri di `google_workspace_registry.json` (ID diambil dari URL `/d/<id>/`).
3. Perbarui `updated_at`, jalankan `npm run check`, dan catat di log riwayat.

## 5. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-03 | Claude Code (AI) | Registry awal: root + 2 folder Drive, 1 Sheets, 2 Docs (LOG-010). |
| 0.2 | 2026-11-03 | Claude Code (AI) | + 5 folder dari LOG-011; field sinkronisasi untuk `pull_sheets` (LOG-012). |
| 0.3 | 2026-11-03 | Claude Code (AI) | Laporan PSTF 1 mengikuti template LaTeX 5 bab: struktur, `tor_rfp`, pengerja & reviewer 15 bagian (LOG-024). |
| 0.4 | 2026-11-03 | Claude Code (AI) | Koreksi PM: laporan PSTF 1 kembali ke 4 bab Panduan (11 bagian); + `authoring`, `latex_working_copy`, `members` (5 orang) (LOG-025). |
| 0.5 | 2026-11-04 | Claude Code (AI) | + `tor_rfp_pdf` (ID Drive PDF RFP dari unggahan Antigravity, LOG-026); akses umum Drive terverifikasi Dibatasi (LOG-028). |
| 0.6 | 2026-11-04 | Claude Code (AI) | + `drive.files`: P&ID DME-PID-002 Rev B (03_CAD_DWG) dan ASME PTC 19.3 TW-2016 (00_CORE_GUIDELINES), diunggah PM, diverifikasi lewat konektor (LOG-038). |
| 0.7 | 2026-11-05 | Antigravity (AI) | + `drive.files`: P&ID DME-PID-002 Rev B A3 DXF & gambar pratinjau PNG (03_CAD_DWG) diunggah ke Drive (LOG-056). |
| 0.8 | 2026-11-05 | Antigravity (AI) | + `drive.files`: Master Legend P&ID Rev 1 DXF & gambar pratinjau PNG (`03_CAD_DWG/symbol_libraries`) diunggah ke Drive (LOG-060). |
| 0.9 | 2026-11-26 | Claude Code (AI) | `drive.files` dilengkapi jadi 36 berkas dalam 6 grup (standar & acuan, PFD Rev B + arsip Rev A, P&ID, template & library CAD, slide bimbingan, bukti WO-031, desain cockpit); `tab_links` laporan per bab; status FDS/Instrument Index/laporan diperbarui (LOG-090). |
| 1.0 | 2026-12-13 | Claude Code (AI) | + PFD/P&ID Rev E (PDF, DXF, PNG review) sebagai revisi terkini; Rev C/D (PNG review, PDF/DXF PFD Rev C) ditambahkan sebagai arsip; entri Rev A/B ditandai `archived`; catatan WO-031 jadi 240/360/400 °C; catatan FDS/Instrument Index diperbarui (LOG-106). |
| 1.2 | 2026-12-13 | Claude Code (AI) | Grup baru "Lampiran Dokumen Terkendali": folder `07_FINAL_DELIVERABLES_PDF/LAMPIRAN_DOKUMEN_TERKENDALI_PSTF1` dengan URS-IC-DME-REA-001 Rev 0, salinan terkendali FDS Rev 0.5.4, IDX-IC-DME-REA-001 Rev D, EST-IC-DME-REA-001 Rev 0 (masing-masing Google Docs + PDF; header/footer gaya ISO, halaman x dari y) (LOG-109). |
| 1.1 | 2026-12-13 | Claude Code (AI) | Rev E disetujui PM; entri BFD draf dan logo UGM Laporan ditambahkan; 4 PNG dibagikan via tautan untuk disisipkan ke Laporan; FDS `data_status` REV 0.5.4; Laporan `data_status` DRAF G2 (LOG-107). |
