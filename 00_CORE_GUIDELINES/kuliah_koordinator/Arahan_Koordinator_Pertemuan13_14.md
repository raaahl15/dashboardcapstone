---
id: "GUIDE-KULIAH-P13-P14"
title: "Arahan Dosen Koordinator PSTF, Kuliah Pertemuan 13 dan 14 (dari rekaman)"
category: "Academic Guideline"
standard: "Panduan PSTF Prodi Teknik Fisika DTNTF FT UGM, 2026"
target_files:
  - "Transkrip_Kuliah_PSTF_Pertemuan13.txt"
  - "Transkrip_Kuliah_PSTF_Pertemuan14.txt"
generated_by: "Claude Code (Rakai) atas permintaan PM, 2026-12-13 (LOG-108; status keputusan LOG-109)"
source_data:
  - "Transkrip rekaman kuliah Pertemuan 13 dan 14 (diunggah PM 2026-12-13; salinan di folder ini)"
author: "Claude Code (AI), ringkasan untuk PM Rahul Ghulam Hidayatulloh"
reviewer: "Rahul Ghulam Hidayatulloh"
status: "Diajukan"
review_evidence: "Keputusan PM 2026-12-13 atas 5 butir (LOG-109)"
google_ref: ""
last_updated: "2026-12-13"
tags: ["Kuliah", "Dosen Koordinator", "PSTF 1", "PSTF 2", "Pengumpulan"]
---

# Arahan Dosen Koordinator PSTF: Pertemuan 13 dan 14

Ringkasan ini disusun dari transkrip rekaman. Transkrip adalah hasil pengenalan suara, jadi ada kata yang mungkin salah dengar. Angka waktu `[mm:ss]` merujuk transkrip di folder ini. Bila ringkasan ini berbeda dengan Panduan PDF, ikuti pernyataan dosen yang terbaru dan konfirmasikan bila ragu.

## 1. PSTF 1: pengumpulan

| Butir | Arahan dosen | Rujukan |
| :--- | :--- | :--- |
| Waktu kumpul | Sekitar **1 minggu setelah masa ujian terakhir** (UAS); "masih punya banyak waktu" | P14 [08:50] |
| Cara kumpul | **Google Form** dari dosen: nama anggota dan **link Google Drive** yang memuat semua berkas, tidak hanya PDF tetapi juga **berkas AutoCAD** dan lainnya | P14 [01:20:30] |
| Jumlah luaran | Dua laporan saja (PSTF 1 dan PSTF 2), tetapi **lampirannya banyak**. Dokumen-dokumen masuk ke dalam laporan sebagai lampiran | P13 [19:36]–[20:15] |
| Yang terpenting | **Lampiran**. Di industri yang diserahkan adalah dokumen, bukan laporan; laporan hanya syarat kelulusan dan menceritakan bagaimana dokumen dibuat | P13 [02:13]–[03:45], [05:27] |
| Format lampiran | Tiap dokumen lampiran berformat dokumen standar (gaya ISO): judul, nomor dokumen, pembuat, pelapor, jumlah halaman; **header dan footer** dokumen menunjukkan identitas ini | P13 [03:45]–[05:27] |
| Contoh dokumen lampiran | URS, PFD (gambar standar), P&ID (A3 standar), estimasi CAPEX-OPEX | P13 [03:45]–[04:39] |
| URS | Disebut "dibuat dua kali" (narasi di laporan dan dokumen standar di lampiran) [03:45]. Saat ditanya apakah URS perlu dokumen sendiri bila sudah ada FDS, dosen menjawab URS "bisa dimasukkan ke bagian laporan saja" [06:16]. Arahan ini belum tegas | P13 [03:45], [06:16] |
| Template | Pada template PSTF 1, isian **pembimbing/praktisi industri dicoret dulu**; industri baru masuk di PSTF 2 | P13 [20:33] |
| CAPEX-OPEX | Masih **estimasi**, belum perlu sizing atau pemilihan jenis sensor. OPEX bebas diasumsikan, tetapi perhatikan **suku cadang (spare)** untuk pemeliharaan. Harus realistis | P13 [07:17]–[07:50], [12:25], [16:50] |
| Pemilihan sensor | Di PSTF 1 belum memilih jenis sensor; cukup "Pressure Transmitter" di P&ID | P13 [07:50] |
| Penilaian | Pembimbing memberi nilai berbeda untuk anggota yang aktif dan tidak aktif, termasuk di PSTF 1 | P14 [22:45] |
| Penilai industri | Dulu tiga rancangan terbaik dipilih praktisi industri dari sisi **realistis dan dapat diimplementasikan**, bukan nilai akademis | P13 [16:50]–[18:20] |

## 2. PSTF 2: lingkup menurut dosen

### Wajib
1. **Tabel HAZOP** (Excel; dosen akan membagikan contoh). Forum diskusi HAZOP multidisiplin tidak perlu. Kolomnya: Node, parameter/design intent, guideword, deviasi, penyebab, konsekuensi, likelihood × severity, safeguard, penanggung jawab. Hanya deviasi kuning/merah yang ditulis; safeguard harus menurunkan risiko minimal satu tingkat. Hasil HAZOP **mengubah P&ID**. Dokumen masukannya: PFD final, Draf P&ID, URS, FDS, HMB, datasheet peralatan. (P13 [00:00]–[47:20])
2. **Instrument Specification ISA S20** dalam Excel: memilih jenis sensor (RTD/TC/pyrometer; piezoresistif/kapasitif; orifice/venturi/Coriolis/turbin/magnetik/vortex; hidrostatik/ultrasonik). P&ID ikut disesuaikan. (P13 [53:40]; P14 [00:00]–[01:15], [16:45])
3. **Sizing**: orifice, control valve, dan ukuran pipa (perkiraan). Boleh memakai **InstruCalc** (lisensi di lab multifisika), tetapi hasil perhitungannya dicantumkan dan teorinya harus dipahami. (P13 [48:15]–[53:40], [01:18:00]; P14 [01:02:15])
4. **P&ID detail (menuju AFC)**: ukuran pipa dan katup, reducer, FO/FC, instrumen lokal (gauge, level gauge), perubahan dari HAZOP. (P14 [25:35]–[38:20])
5. **Instrument Loop Diagram ISA-5.4**: satu diagram per loop atau titik monitoring; berisi FY, I/P, suplai udara 20 psi dan listrik, field, JB, marshalling, control room, nomor terminal, warna kabel. (P14 [03:30], [41:30]–[01:00:00])
6. **System Communication Network Diagram**: Level 1 (PLC/kontroler), Level 2 (SCADA/DCS), Level 3, opsional Level 4 (ERP), konsisten dengan loop diagram. (P14 [04:25], [01:12:40])
7. **Implementasi HMI** di perangkat lunak gratis, misalnya CODESYS. (P13 [10:12]–[11:51]; P14 [04:25])
8. **Bill of Material khusus instrumentasi**: harga estimasi, merek riil; BoM **tidak boleh melebihi** estimasi CAPEX-OPEX PSTF 1. (P13 [08:41]–[09:49], [12:52]; P14 [17:45])

### Tidak wajib atau ditiadakan
- **Hook-up drawing** (3D) tidak perlu. (P13 [00:38])
- **Material Requisition** tidak perlu. (P13 [01:28])
- **SIL** tidak wajib, karena lingkup mahasiswa adalah BPCS; boleh dibahas bila ada waktu. (P14 [01:19:05])
- **JB wiring dan cable schedule**: "mungkin masih bisa" dikerjakan. (P13 [01:28])

### Seminar PSTF 2
- **Seminar terbuka**, per empat kelompok, di depan pembimbing dan dosen/praktisi industri. Nilainya **perorangan**, diumumkan lewat transkrip nilai. Akan ada pertanyaan "mengapa memilih sensor ini". (P13 [18:45]; P14 [05:25]–[07:15], [22:45], [01:25:20])
- Waktunya fleksibel: PSTF 2 boleh dikerjakan saat libur antarsemester, jadi bisa lulus lebih cepat. (P14 [11:40])
- Nomor loop dan nomor JB harus dikoordinasikan dengan **satu grup besar** (Area 2 dan 3) agar tidak bentrok. (P14 [47:30], [52:30])

## 3. Dampak ke proyek Area 1

| No | Temuan | Kondisi proyek sekarang | Tindak lanjut usulan | Status |
| :---: | :--- | :--- | :--- | :--- |
| 1 | Pengumpulan lewat Google Form + link Drive berisi semua berkas termasuk AutoCAD | Drive `CAPSTONE_DME_AREA1` sudah memuat PDF/DXF Rev E; folder `07_FINAL_DELIVERABLES_PDF` ada | Siapkan satu folder serahan berisi laporan PDF, lampiran, DWG/DXF, dan Excel CAPEX; tunggu Form dari dosen | Terbuka |
| 2 | Batas waktu kira-kira 1 minggu setelah UAS, bukan 15 Des | RFP dan Blueprint memakai FEED 15-12-2026 (= G2) | PM menetapkan tenggat **25 Des 2026** (LOG-109); Blueprint §1.7 dan fallback cockpit diperbarui | Diputuskan (LOG-109) |
| 3 | Lampiran berupa dokumen terkendali (header/footer: judul, no. dokumen, rev, pembuat/pemeriksa/penyetuju, halaman x dari y) | Laporan baru punya Lampiran A (P&ID) dan B (logbook). FDS punya no. dokumen tetapi belum header/footer gaya ISO | Tambah lampiran dokumen terkendali: FDS-IC-DME-2026-001, PFD DME-PFD-001 A3, P&ID DME-PID-002 A3, Master Instrument Index, Estimasi CAPEX-OPEX; URS menunggu butir 4 | Selesai (LOG-109): Lampiran C Laporan + folder Drive LAMPIRAN_DOKUMEN_TERKENDALI_PSTF1 (URS, FDS, IDX, EST sebagai Google Docs + PDF; PFD/P&ID dengan title block) |
| 4 | URS: dokumen tersendiri atau cukup di laporan | URS-011 s.d. URS-054 ada di Bab 1.3 | PM: URS tampil di Bab 1.3 **dan** sebagai dokumen terkendali URS-IC-DME-REA-001 Rev 0 (struktur templat URS bersama Area 1-3) | Selesai (LOG-109) |
| 5 | Isian praktisi/pembimbing industri dicoret di PSTF 1 | Lembar Pengesahan memuat "Praktisi Industri" ×2 (dikosongkan, LOG-107) | Dua baris Praktisi Industri dihapus dari lembar pengesahan | Selesai (LOG-109) |
| 6 | CAPEX-OPEX estimasi, OPEX memperhitungkan spare | OPEX sudah memuat suku cadang 3 %/tahun, cadangan I/O 20 %; harga vendor sebagai estimasi | Sudah sesuai | Sesuai |
| 7 | BoM PSTF 2 tidak boleh melebihi estimasi | CAPEX I&C Area 1 USD 655.641 (Bab 4, EST-IC-DME-REA-001 Rev 1, harga referensi Dosen Koordinator; LOG-145) | Jadikan batas atas BoM PSTF 2 | Catatan PSTF 2 |
| 8 | SIL tidak wajib; hook-up dan MR tidak perlu | Panduan dan Blueprint mencantumkan SIL (IEC 61511), hook-up 3D (API RP 551), C&E; P&ID memuat TSHH-102 2oo3 | Rencana PSTF 2 di Blueprint §1.7 v2.6 disesuaikan | Selesai (LOG-109) |
| 9 | Pemilihan sensor akan ditanyakan di seminar | Index sudah menulis TE-101/TE-102 termokopel tipe K, LT-105/113 DP, FE-101 orifice | Siapkan justifikasi. Menurut dosen RTD dipakai sampai sekitar 400 °C, sedangkan suhu bed R-101 250 °C (rentang 0–500 °C), jadi pilihan termokopel perlu alasan (respons cepat, multi-titik, rentang trip) | Catatan PSTF 2 |
| 10 | Nomor loop dan JB dikoordinasikan dengan Area 2 dan 3 | Tag Area 1 memakai seri 1xx (LOG-014/015) | Sepakati awalan JB per area dengan firma Area 2/3 sebelum loop diagram | Catatan PSTF 2 |
| 11 | Nilai individual, termasuk di PSTF 1 | Logbook 12 baris sudah diajukan ke dosen; WO per anggota tercatat di cockpit | Pastikan logbook dan WO menunjukkan kontribusi tiap anggota | Berjalan |
