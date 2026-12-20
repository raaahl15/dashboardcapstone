# Rencana Revisi Laporan PSTF 1 (LOG-155)

**Tanggal:** 21 Desember 2026

**Dasar:** pembekuan dokumen teknis Area 1 (LOG-155). Revisi Laporan hanya boleh menyalin isi dokumen yang sudah dibekukan. Tidak ada nilai desain baru.

**Berkas:** `07_FINAL_DELIVERABLES/reports/laporan_pstf1/sections/*.tex`.

**Cara pindai:** grep rujukan usang (`Rev A–E`, `Rev 0/1` lama, `TBD`, `draft`, `DME-PFD`, `IO_List RevD`, angka ekonomi lama).

## Revisi dokumen yang dibekukan (acuan)

| Dokumen | Revisi beku |
|---|---|
| URS | Rev 2 |
| FDS | Rev 1 (Terkendali dan Master) |
| PFD | Rev 1 |
| P&ID | Rev 1 |
| BFD | Rev 1 |
| IDX | Rev 2 |
| EST | Rev 2 |
| DBS | Rev 2 |
| LEG | Rev 3 |
| TPL | Rev 3 |
| LIB-001..007 | Rev 1 |
| PRO | Rev F |
| Alarm DB | Rev 0 |
| PSV-101 | set 16,1 barg |

## Butir revisi per bagian

| No | Bagian | Lokasi | Kondisi sekarang | Revisi |
|---|---|---|---|---|
| L-01 | Ringkasan | baris 5, 9 | P&ID/PFD Rev E, URS Rev 0, TBD | Ganti ke revisi beku; ringkas status TBD |
| L-02 | Bab 1 catatan T-101 | baris 34 | Rev D/E | Rujuk PFD/P&ID Rev 1, FDS Rev 1 §1.1 |
| L-03 | Bab 1.3 URS | baris ±273–360 | Isi URS Rev 0 | Selaraskan dengan URS Rev 2 (URS-053 tiga kelas alarm LIB-006, Tabel 3.1 no. 14 AACE, tanggal approval) |
| L-04 | Bab 1 tabel TBD | baris 458–464 | TBD-01..07, sebagian sudah ditutup LOG-144..148 (sizing PSV/CV, T-101) | Perbarui status tiap TBD: ditutup oleh dokumen mana / tetap ke PSTF 2 |
| L-05 | Bab 2 pembuka | baris 3, 10 | "FDS Rev 0.5.4", P&ID Rev E | FDS Rev 1, P&ID Rev 1 |
| L-06 | Bab 2 isi | baris 8–225 (±17 TBD) | Placeholder TBD dari FDS draf | Isi dari FDS Rev 1, IDX Rev 2 dan Alarm DB; sisa TBD hanya yang memang ke PSTF 2 |
| L-07 | Bab 3 rujukan gambar | baris 4, 15, 47, 51, 248, 304–331, 386 | PFD/P&ID Rev E, status IFR | PFD Rev 1 / P&ID Rev 1 IFC; gambar diganti PNG dari PDF beku |
| L-08 | Bab 3 Gbr 3.2 BFD | baris 325 | `BFD..._draft.png` | Ganti ke BFD Rev 1 |
| L-09 | Bab 3 Tabel 3.3 pemeriksaan silang | baris 71–97 | DME-PFD-004, P&ID Rev B, riwayat Rev A–D | Biarkan sebagai riwayat; tambah satu kalimat status akhir (Rev 1) |
| L-10 | Bab 3 baris 373–374 | | Rev C/D | Cek konteks: riwayat dibiarkan, status akhir diperbarui |
| L-11 | Bab 4 | baris 4–16, 48, 217 | EST Rev 1; perbandingan dengan Rev 0 | EST Rev 2 (alpha 1/3); angka tetap (CAPEX I&C 655.641, NPV 1,26 jt, IRR 18,2 %) kecuali beda dengan EST Rev 2 |
| L-12 | Lampiran A.1–A.7 | baris 24–36 | URS Rev 1, FDS Rev 0, PFD/P&ID Rev E, IDX Rev 1, EST Rev 1, DBS Rev 0 | Ganti ke revisi beku dan status (IFU/IFC); jumlah halaman |
| L-13 | Lampiran daftar halaman | baris 39–105 | Nama berkas Rev0/Rev1 | Sesuaikan `\sisiphalaman` dengan PDF beku (jumlah halaman berubah) |
| L-14 | Lampiran C native | baris 133–139 | Nama berkas Rev0/RevE/RevD | Sama persis dengan isi folder 03_NATIVE (9 berkas) |

## Urutan kerja

1. Salin PDF beku ke folder lampiran Laporan; render PNG baru untuk PFD, P&ID dan BFD.
2. Kerjakan L-12 sampai L-14 dulu karena mekanis.
3. Kerjakan L-01, L-02, L-05, L-07, L-08, L-11 (ganti rujukan).
4. Kerjakan L-03, L-04, L-06 (isi substansi; paling besar).
5. Kerjakan L-09 dan L-10 (catatan status).
6. Build pdflatex 3×, lalu grep ulang pola usang (target: hanya baris riwayat).
7. Unggah Laporan ke Drive (yang lama diarsipkan `_superseded_LOG15x`), lalu perbarui Matrix, daftar isi serahan, zip LaTeX dan LOG.

## Perkiraan beban

- Mekanis (L-01, 02, 05, 07, 08, 11–14): sekitar 1 sesi.
- Substansi (L-03, 04, 06): sekitar 1 sesi. Bab 2 adalah bagian terbesar.
