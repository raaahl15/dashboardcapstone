---
id: "SIM-DWSIM-DME-001"
title: "Model Simulasi Proses Dehidrasi Metanol Menjadi Dimethyl Ether (DME)"
category: "Process Simulation"
standard: "ISO 10628 (PFD) / CAPE-OPEN"
target_files:
  - "DME.dwxmz"
generated_by: ""
source_data:
  - "RFP KAK-IC-DME-2026-001 (model referensi klien; Tabel 1 identik, LOG-024)"
simulation_software: "DWSIM 6.5.0.0 (dibaca dari GeneralInfo file, LOG-019)"
property_package: "NRTL (dibaca dari file, LOG-019)"
compounds: ["Methanol", "Water", "Dimethyl ether"]
author: "Ihsaan Zauhair Tsaqif Prawira (PIC)"
reviewer: ""
status: "ACC Pembimbing"
review_evidence: "Cek ulang independen neraca 2026-12-20 (LOG-137); HMB menjadi basis PFD/P&ID Rev 0 IFC, URS, FDS, IDX, EST dan DBS yang disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng.; audit lintas dokumen LOG-147/148 cocok"
google_ref: ""
last_updated: "2026-12-21"
tags: ["DWSIM", "HMB", "Area-100", "Area-200"]
---

# Panduan Model Simulasi: DME.dwxmz

> ✅ **Status Review Internal (2026-12-20, LOG-137).** Model adalah **model referensi klien dari RFP** (LOG-024) dan tidak diubah firma. Konvergensi, neraca, dan kondisi operasi sudah diperiksa ulang secara independen (§3). Reviewer PIC belum mengisi; status naik ke *Diajukan* setelah IH dan reviewer menyetujui.

## 1. Tujuan & Basis Desain
Memodelkan konversi metanol menjadi DME melalui dehidrasi katalitik fase gas:
$$2\,\text{CH}_3\text{OH} \rightleftharpoons \text{CH}_3\text{OCH}_3 + \text{H}_2\text{O} \qquad (\Delta H_r \approx -23{,}4\ \text{kJ/mol pada 25 °C})$$

| Butir | Nilai | Sumber / rujukan |
| :--- | :--- | :--- |
| Asal model | Model referensi klien; fraksi mol S-08…S-11 di Tabel 1 RFP identik (selisih ≤ 7×10⁻⁵). Metadata: disimpan 2021-05-25, DWSIM 6.5.0.0, zona +05:30 | RFP KAK-IC-DME-2026-001 §2.3 Tabel 1; LOG-019, LOG-024 |
| Paket properti, komponen | NRTL; metanol, air, DME | File model |
| Umpan segar S-101 | 8.321,3 kg/jam, 25 °C, 1,0 bar(a), x MeOH 0,983 / H₂O 0,017 | HMB DWSIM |
| R-101 | *Conversion reactor* isotermal 250 °C, 14,7 bar(a), konversi metanol per lintasan **80,0 %**, duty −733 kW (setara ΔH ≈ −20,6 kJ/mol DME pada 250 °C) | HMB DWSIM; pola Turton dkk. (2018) App. B.1 Unit 200 |
| Kinetika dan kesetimbangan | Tidak ada di model (konversi dipatok). Dipakai di Laporan Bab 1: Berčič & Levec (1993) untuk γ-Al₂O₃; Keq ≈ 19,5 pada 250 °C (WVU); bentuk orde satu Turton (Bondiera & Naccache, 1991) untuk ukuran unggun ±32,5 m³ | Laporan PSTF 1 subbab 1.2.1, 1.2.5; TBD-04 ditutup 13 Des 2026 |
| Batas suhu katalis | 400 °C; suhu adiabatik keluaran 371 °C | Turton dkk. (2018); Catizzone dkk. (2018); WO-031 diterima dosen |
| Produk DME (S-08, Area 2) | 5.891,5 kg/jam, x DME 0,999983 (**> 99,99 % mol**, spesifikasi RFP §2.2) → **47.132 t/tahun** pada 8.000 jam/tahun | HMB DWSIM; RFP §2.2; EST-IC-DME-REA-001 Rev 2 |
| Konversi metanol keseluruhan (dengan daur ulang) | 99,5 % | Neraca komponen §3 |

## 2. Struktur Flowsheet (tag DWSIM)
Daftar objek berikut diambil dari ekstraksi otomatis `hmb_streams.json` (2026-11-03):

| Kelompok | Objek DWSIM |
| :--- | :--- |
| Material stream | `S-01` s.d. `S-14` (14 stream) |
| Pompa | `PUMP-01`, `PUMP-02` |
| Mixer | `MIX-01` |
| Heater / Cooler | `HEAT-01`, `COOL-01`, `COOL-02` |
| Reaktor | `RC-01` (Conversion Reactor) |
| Kolom distilasi | `CSCOL-01`, `CSCOL-02` (CAPE-OPEN Unit Operation) |
| Recycle | `REC-01` |
| Objek tanpa tag | 1 objek: `GO_MasterTable` (tabel tampilan DWSIM, bukan unit operasi; diperiksa 2026-11-03, LOG-014) |

Alur (diverifikasi dari konektor objek di XML model, LOG-014): umpan metanol `S-01` → `PUMP-01` → `S-02` → `MIX-01` (bertemu recycle `S-14`) → `S-03` → `HEAT-01` → `S-04` → `RC-01` → `S-05` (+ outlet cair `S-06`, laju nol) → `COOL-01` → `S-07` → `CSCOL-01` (puncak `S-08` produk DME; bawah `S-09`) → `CSCOL-02` (`S-10` metanol → `PUMP-02` → `COOL-02` → `REC-01` → `S-14`; `S-11` air).

**Lingkup Area 1** (keputusan PM 2026-11-03): `S-01`…`S-07` + `S-14`. Pabrik dibagi 3 area: Area 1 reaktor (firma ini), Area 2 distilasi 1 (`CSCOL-01`), Area 3 distilasi 2 (`CSCOL-02` + loop recycle). `S-07` keluar ke Area 2 (dikonfirmasi Area 2, LOG-136); `S-14` masuk dari Area 3 (dikonfirmasi Area 3 13 Des 2026). Pemetaan ke tag pabrik ada di [`../tag_map.csv`](../tag_map.csv) (status FINAL; companion `tag_map.md`).

## 3. Verifikasi Model (cek ulang 2026-12-20, LOG-137)
| Cek | Hasil |
| :--- | :--- |
| Hash model vs HMB | sha256 `DME.dwxmz` = `meta.source_sha256` di `hmb_streams.json` (model tidak berubah sejak ekstraksi 3 Nov 2026) |
| Konvergensi | Semua objek `Calculated`, tanpa pesan galat; recycle `REC-01` tertutup |
| Neraca massa per unit | Galat maksimum 0,027 % (`MIX-01`, toleransi recycle); unit lain 0,000 %; batas 0,5 % |
| Neraca massa pabrik | S-01 8.321,3 kg/jam masuk; S-08 + S-11 8.318,5 kg/jam keluar; selisih 0,034 % |
| Stoikiometri R-101 | MeOH bereaksi 255,79 kmol/jam → DME 127,89 + H₂O 127,89 kmol/jam (½ : ½) |
| Konsistensi data | Σ fraksi mol = 1 di semua aliran; laju massa ÷ laju molar = BM campuran |
| Energi | E-101 4.726 kW dan E-102 3.246 kW sesuai orde perkiraan sensibel + laten; utilitas Bab 4 (CW 279,5 t/jam, minyak panas ±74 t/jam, kukus 1,12 t/jam) konsisten dengan duty |

**Keterbatasan:** model tidak memuat T-101, katup kendali, rugi tekanan pipa, dan kinetika. Kondisi tekanan hidraulik (P-101 ΔP ~17 bar, T-101 ~16,7 bar(a), ΔP E-102 0,5 bar + PV-103 ~3,8 bar) ditetapkan di FDS-IC-DME-REA-001 Rev 1 §1.1 dan dicatat di PFD/P&ID Rev 1 (catatan J/N), di atas HMB ini; laju dan komposisi tetap dari model.

## 4. SOP Pembaruan & Ekstraksi Data
1. Buka `DME.dwxmz` di DWSIM, jalankan solver, pastikan seluruh objek konvergen.
2. Simpan file.
3. Jalankan `npm run sync:dwsim` (`tools/dwsim/export_hmb.py`, LOG-019): mengekstrak T, P, laju alir, komposisi, properti, dan duty, lalu memvalidasi neraca massa (≤ 0,5 %). Skrip gagal dan tidak menulis file bila data tidak lengkap. Kamus data: `exported_data/hmb_streams.md`.
4. Commit `DME.dwxmz` bersama `hmb_streams.json` dalam satu commit.

## 5. Log Revisi
| Rev | Tanggal | Penulis | Deskripsi |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-02 | Antigravity (AI) | Draf awal companion. |
| 0.2 | 2026-11-03 | Claude Code (AI) | Status → WIP; perbaiki rujukan skrip; daftar objek dari hasil ekstraksi; tandai bagian yang perlu dikonfirmasi PIC (LOG-004). |
| 1.0 | 2026-12-20 | Claude Code (AI) | Tanda *[PERLU DIKONFIRMASI]* diganti nilai dan rujukan (RFP, Turton, Berčič & Levec, EST Rev 0); kemurnian produk mengikuti RFP > 99,99 % mol; hasil cek ulang neraca §3; status → Review Internal (LOG-137). |
| 1.1 | 2026-12-21 | Claude Code (Rakai) | Status → ACC Pembimbing (HMB basis dokumen yang disetujui dosen); rujukan tekanan hidraulik ke FDS Rev 1 §1.1 dan PFD/P&ID Rev 1 (LOG-148). |
