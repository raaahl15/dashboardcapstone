---
id: "MIRROR-FDS-IC-DME-REA-001"
title: "Mirror teks FDS-IC-DME-REA-001 (dari Google Docs)"
category: "Mirror"
standard: "ISA-5.06.01 / NAMUR NA 35"
target_files: []
generated_by: "Claude Code via konektor Google Docs (read_doc) + doc2md sederhana; dibangun ulang penuh dari master Rev 0.5.4 pada 2026-12-13 (LOG-107), diperbarui ke Rev 0 pada 2026-12-20 (LOG-141) dan ke Rev 1 pada 2026-12-21 (LOG-148)"
source_data:
  - "Google Docs 1PFiIfHzHZzQxRegLekQ-NUGTXEvloy-lQOi0O3T34wg (Rev 1, 2026-12-21)"
author: "Altaf Ramadhan Parvez (PIC dokumen master)"
reviewer: "Jonathan Pangihutan Michael Siahaan"
status: "ACC Pembimbing"
review_evidence: "Disetujui Dosen Pembimbing 20-12-2026 (LOG-141); revisi Rev 1 dari audit LOG-147 disetujui 21-12-2026 (LOG-148)"
google_ref: "https://docs.google.com/document/d/1PFiIfHzHZzQxRegLekQ-NUGTXEvloy-lQOi0O3T34wg/edit"
last_updated: "2026-12-21"
tags: ["Mirror", "FDS", "Generated"]
---

> 🔁 **MIRROR READ-ONLY.** Master ada di Google Docs (`google_ref`). File ini salinan teks untuk pemeriksaan otomatis (`tools/validate_tags.py`). Jangan edit di sini; perbarui mirror setiap kali master berubah.
# Functional Design Specification (FDS) & Control Narrative

**Proyek:** Pabrik Dimethyl Ether (DME) Berbasis Dehidrasi Metanol, Area 1

**No. Dokumen:** FDS-IC-DME-REA-001

**Standar acuan:** ISA-5.06.01 / NAMUR NA 35

**PIC:** Altaf Ramadhan Parvez

**Reviewer:** Jonathan Pangihutan Michael Siahaan

**Status:** Final (IFU), disetujui Dosen Pembimbing

**Revisi: 1 (2026-12-21)**

**Status isi:** **FINAL REV 1 (IFU), DISETUJUI DOSEN PEMBIMBING.** Disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng. pada 20 Desember 2026 (Rev 0); Rev 1 (21 Desember 2026) menindaklanjuti audit lintas dokumen LOG-147 yang disetujui. Isi diselaraskan dengan URS-IC-DME-REA-001 Rev 2, PFD PFD-IC-DME-REA-001 Rev 1 (IFC), BFD-IC-DME-REA-001 Rev 1, P&ID PID-IC-DME-REA-001 Rev 1 (IFC), Master Instrument Index IDX-IC-DME-REA-001 Rev 2 (59 tag), dan Master Alarm Database Rev 0. Setpoint mengikuti HMB DWSIM (model DME.dwxmz tidak diubah). Nilai bertanda [TBD] belum boleh dikutip sebagai hasil desain. Label [TBD PSTF 2] menandai butir yang memang masuk lingkup PSTF 2 (data vendor katalis, disiplin proses, HAZOP/LOPA, atau komisioning), sedangkan [TBD sebelum G2] menandai butir yang masih harus ditutup tim sebelum Evaluasi PSTF 1; sejak Rev 0 tidak ada lagi butir [TBD sebelum G2]. Batas alarm dan toleransi loop ditetapkan PM pada Rev 0.5.1 sebagai keputusan proyek dan diverifikasi ulang pada rasionalisasi alarm PSTF 2. Panduan Capstone (BAB III Bagian 3.1, Lampiran 3A Bab 2) mewajibkan FDS menjelaskan urutan start-up, operasi normal, dan shutdown secara sekuensial; bagian itu ada di Bab 5 sampai 7, sedangkan daftar loop dengan CV, MV, dan DV ada di Tabel 2.1.

## 1. Ruang Lingkup & Rujukan

**Batas sistem.** FDS ini mencakup kendali regulatori dan alarm seksi reaktor Area 1 (area 100), mulai dari umpan metanol segar S-101 dari tangki OSBL sampai efluen S-107 yang keluar ke Area 2 (kolom distilasi 1), ditambah metanol daur ulang S-114 yang masuk dari Area 3. Peralatan dalam lingkup adalah P-101A/B, T-101, E-101, R-101 (termasuk sisi kukus), dan E-102. Fungsi SIS (TSHH-102, XV-102) hanya dirujuk; logika dan target SIL dirinci pada PSTF 2 (HAZOP dan LOPA).

**Sinyal dan aliran antarmuka.** Ke Area 2: S-107 (89 °C, 10,4 bar(a)) setelah katup tekanan balik PV-103. Dari Area 3: S-114 (2.234,7 kg/jam, 25,3 °C) yang harus tiba pada tekanan minimal sekitar 16,9 bar(a) agar dapat masuk T-101 (Bab 1.1). Firma Area 3 mengonfirmasi tekanan kirim 15,5 bar(a) (13 Des 2026), sehingga PM memutuskan (20 Des 2026) pompa booster daur ulang pada S-114 dipasang di sisi Area 1 dan dirancang pada PSTF 2 (Bab 4). Kondisi S-107 dikonfirmasi firma Area 2 (20 Des 2026). Utilitas: minyak panas 300/200 °C untuk E-101, air umpan ketel dan kukus 21 bar(a) untuk R-101, air pendingin 30/40 °C untuk E-102, N2 untuk blanket T-101, serta flare untuk PSV-101, PSV-102, dan PV-116B.

**Dokumen rujukan:** RFP KAK-IC-DME-2026-001; URS-IC-DME-REA-001 Rev 2 (URS-011 sampai URS-054, TBD-01 sampai TBD-08) dan Laporan PSTF 1 Bab 1; DBS-IC-DME-REA-001 Rev 2 (I&C Design Basis); EST-IC-DME-REA-001 Rev 2; BFD-IC-DME-REA-001 Rev 1; PFD PFD-IC-DME-REA-001 Rev 1 (IFC); P&ID PID-IC-DME-REA-001 Rev 1 (IFC); LEG-IC-DME-GEN-001 Rev 3; TPL-IC-DME-GEN-001 Rev 3; Master Instrument Index & IO List (Google Sheets, 59 tag; IDX-IC-DME-REA-001 Rev 2); Master Alarm Database ISA-18.2 Rev 0; kalkulator CALC_ISA75 2.0, CALC_API520 2.1, CALC_ISO5167 2.0, dan CALC_ASME_VIII_Vessel 1.0; HMB DWSIM DME.dwxmz; ANSI/ISA-5.06.01, ANSI/ISA-5.1-2024, ANSI/ISA-18.2, ANSI/ISA-101.01, dan IEC 61511.

**Singkatan:** AUTO/MAN/CAS = mode otomatis/manual/kaskade; BFW = air umpan ketel; CV = variabel terkendali; MV = variabel termanipulasi; DV = variabel gangguan; FC/FO = fail-closed/fail-open; HMB = neraca massa dan energi; OSBL = di luar batas unit; SP = setpoint; SIS = sistem instrumentasi keselamatan; TBD = belum ditetapkan.

### 1.1 Basis Sizing Instrumen

Bagian ini menetapkan dasar sizing instrumen Area 1 yang tidak diatur dalam RFP KAK-IC-DME-2026-001 dan sebelumnya hanya berupa asumsi di LOG-098 dan LOG-102. Nilai lama dan baru dicatat berdampingan pada tabel berikut, disetujui PM pada 2026-12-13. Basis aliran tetap HMB DWSIM (model DME.dwxmz tidak diubah).

| **Butir** | **Lama (LOG-098/LOG-102)** | **Baru (2026-12-13)** | **Dasar / rujukan** |
| :--- | :--- | :--- | :--- |
| Faktor laju maks./min. | Maks. 1,25 × normal (asumsi); min. belum ditetapkan | Maks. 1,25 × normal; min. 0,5 × normal | Keputusan proyek; tidak ada standar tunggal untuk angka ini |
| Basis dP orifice FE-101 | 25 kPa pada laju normal 8.321 kg/jam (asumsi) | 25 kPa pada skala penuh 11.000 kg/jam; β 0,2–0,7; flange taps | Konvensi rentang DP 0–100 inH2O (0–25 kPa); ISO 5167-2 |
| Hasil FE-101 (S-102, 2" Sch 40) | β 0,518; d 27,21 mm; rentang 0–43,8 kPa; rugi permanen 17,8 kPa | β 0,587; d 30,82 mm; rentang 0–25 kPa ≙ 0–11.000 kg/jam; dP normal 14,3 kPa; rugi permanen 9,1 kPa | ISO 5167-2 (Reader-Harris/Gallagher) |
| Aturan dP katup kendali | 1,0 bar pada laju normal (asumsi) | dP normal ≥ 0,7 bar dan ≥ 20 % dP sistem; bukaan 20–80 % antara laju min. dan maks.; Cv terpasang ≥ 1,2 × Cv maks. | Hall; Baumann (ISA Control Valve Primer); McCarty (Emerson) |
| FV-101 (S-102) | Kv 9,4 normal / 11,7 maks. (dP 1,0 bar tetap) | dP 1,0 / 0,87 / 1,18 bar (normal/maks./min.); Kv 9,36 / 12,57 / 4,30 | ISA-75.01 / IEC 60534-2-1 |
| LV-105 (S-103) | Kv 11,9 normal / 14,8 maks. (dP 1,0 bar tetap) | dP 1,0 / 0,42 / 1,78 bar (normal/maks./min.); Kv 11,87 / 22,93 / 4,45 | ISA-75.01 / IEC 60534-2-1 |
| Tekanan T-101 | Operasi 15,5 bar(a); desain dan set PSV-102 17 barg; pelat 14 mm | Operasi sekitar 16,7 bar(a) (SP PIC-116); desain dan set PSV-102 19 barg; pelat 16 mm | Hidraulik LV-105, E-101 dan line S-103; ASME VIII-1 UG-27 |
| Aturan rentang transmitter | Belum ditetapkan | Aliran (DP): normal 70–80 % span, maks. ≤ 95 %. Tekanan dan suhu: normal 30–75 % span, rentang mencakup alarm, trip dan set PSV. Gauge lokal: normal ≤ 75 % skala penuh. | Edwards & Otterson (2014); praktik umum |

Asumsi perhitungan: panjang ekuivalen 50 m untuk tiap line (isometrik belum ada), penurunan tekanan E-101 0,8 bar, tekanan R-101 dijaga 14,7 bar(a) oleh PIC-103, serta penurunan tekanan bed katalis dan beda elevasi diabaikan. Konsekuensinya, P-101 perlu dP sekitar 17,0 bar (DWSIM 14,5 bar) dengan daya sekitar 6,6 kW (DWSIM 5,65 kW), setpoint PIC-116 naik dari 15,5 menjadi 16,7 bar(a), dan S-114 dari Area 3 harus tiba pada tekanan minimal sekitar 16,9 bar(a) (Area 3 mengonfirmasi 15,5 bar(a); lihat Bab 4). Angka ini dihitung ulang setelah isometrik dan dP bed tersedia. Rujukan: ISO 5167-2; ISA-75.01/IEC 60534-2-1; Hall (The Chemical Engineer); Baumann, ISA Control Valve Primer bab 5; McCarty (Emerson, Chemical Processing 2015); Edwards & Otterson (Measurement & Control 2014); ASME VIII-1 UG-27.

Hasil sizing awal (Rev 1; perhitungan LOG-144 yang disetujui Dosen Pembimbing, rincian di DBS-IC-DME-REA-001 Rev 2 Tabel 7.2; Kv ditulis normal/maks./min.): FV-101 badan 2" (bukaan 42–69 %); LV-105 badan 3" pada line 2" (bukaan 22–64 %); TV-104 Kv 76,9/96,2/38,5, badan 6" pada line 4" (bukaan 42–65 %); TV-109 Kv 335,6/419,5/167,8, butterfly 8" (bukaan 46–69 %); LV-113 Kv 0,81/1,01/0,41, badan 1" trim 40 % (bukaan 41–64 %); PV-111 Kv 5,23/6,54/2,62, badan 1-1/2" (bukaan 44–67 %); PV-116A Kv 1,00/1,25/0,50, badan 1" (bukaan 22–46 %); PV-116B Kv 0,79/0,99/0,40, badan 1" trim 40 % (bukaan 40–63 %); PV-103 Kv 12,42/15,53/6,21, badan 2" pada line 3" (bukaan 51–75 %). Badan LV-105 dan TV-104 lebih besar dari line-nya; pilihan memperbesar line atau menaikkan dP katup diputuskan bersama data vendor pada PSTF 2. PSV-102 memakai orifice API 526 E (kasus overfill 100,5 mm² menentukan; kebakaran API 521 76,6 mm²). PSV-101 memakai orifice K (luas perlu 880,1 mm²) dengan set 16,1 barg dan tekanan balik flare 2 bar(a) sebagai asumsi proyek; nilai akhir menunggu tekanan desain R-101 (TBD-01, PSTF 2). T-101 (D 1,4 m × L 2,8 m): MAWP 21,3 barg, tebal perlu shell 14,57 mm dan head 14,47 mm (≤ pelat 16 mm), uji hidrostatik 27,7 barg, hold-up 11,3 menit pada level 50 %. Kalkulator: CALC_ISA75 2.0, CALC_API520 2.1, CALC_ISO5167 2.0, dan CALC_ASME_VIII_Vessel 1.0.

## 2. Strategi Kendali Regulatori dan Kaskade Reaktor (R-101)

- **Master controller (primary):** temperature controller TIC-101 mengendalikan suhu bed katalis R-101 dari elemen multi-titik TE-101/TT-101. Suhu keluaran E-101 dikendalikan terpisah oleh TIC-104 (TT-104, alarm TAL/TAH-104) yang memodulasi TV-104 pada aliran balik minyak panas.

- **Slave controller (secondary):** flow controller FIC-101 (pengukuran FT-101 dari orifice FE-101) mengatur katup FV-101 (fail-closed) pada line umpan segar S-102 (discharge P-101A/B, sebelum drum T-101; P&ID Rev 1, keputusan PM 13 Des 2026, opsi B sesuai RFP Bagian 2.1); setpoint FIC-101 berasal dari output TIC-101. Karena T-101 kini drum pencampur bertekanan di antara FV-101 dan reaktor, laju umpan reaktor (S-103) mengikuti level T-101 melalui LIC-105/LV-105 di S-103, sehingga respons kaskade TIC-101 terhadap reaktor sedikit lebih lambat (tertunda oleh kapasitas penyangga T-101).

- **Prinsip operasi:** jika suhu bed melampaui setpoint (250 °C), TIC-101 menurunkan setpoint FIC-101 sehingga laju umpan metanol segar berkurang dan pelepasan panas eksotermik ikut turun. Output TIC-101 hanya menjadi setpoint FIC-101. Suhu umpan reaktor dari E-101 diatur sendiri oleh TIC-104, dan suhu pendingin sisi cangkang R-101 diatur PIC-111 melalui tekanan kukus 21 bar(a) (suhu didih 214,9 °C). Arah aksi dan penalaan diverifikasi pada simulasi dinamik (PSTF 2).

### 2.1 Daftar Loop Kendali Regulatori

Tabel 2.1 merangkum loop kendali regulatori Area 1 pada P&ID Rev 1. Setpoint mengikuti HMB DWSIM dan Master Instrument Index. Kolom DV berisi gangguan utama hasil penilaian proses secara kualitatif dan perlu diverifikasi pada simulasi dinamik (PSTF 2).

| **Loop** | **CV (variabel terkendali)** | **MV (elemen akhir, posisi aman)** | **DV (gangguan utama)** | **SP / mode normal** |
| :--- | :--- | :--- | :--- | :--- |
| TIC-101 (master) | Suhu bed R-101 (TE-101/TT-101) | SP FIC-101 (kaskade) | Suhu S-104, aktivitas katalis, tekanan kukus sisi cangkang, laju dan komposisi S-114 | 250 °C; AUTO |
| FIC-101 (slave) | Laju umpan segar S-102 (FT-101) | FV-101 (FC) | Tekanan discharge P-101A/B, tekanan T-101, perpindahan pompa | 8.321 kg/jam; CAS |
| LIC-105 | Level T-101 (LT-105) | LV-105 di S-103 (FC) | Laju S-102 dan S-114, tekanan T-101 | 50 %; AUTO |
| PIC-116 | Tekanan T-101 (PT-116) | PV-116A N2 masuk (FC) dan PV-116B vent ke flare (FC), split range 0–50/50–100 % | Perubahan level T-101, tekanan kirim S-114 | 16,7 bar(a); AUTO |
| TIC-104 | Suhu keluaran E-101, S-104 (TT-104) | TV-104 pada aliran balik minyak panas (FC) | Laju S-103, suhu suplai minyak panas | 250 °C; AUTO |
| PIC-111 | Tekanan kukus sisi cangkang R-101 (PT-111) | PV-111 kukus MP keluar (FO) | Panas reaksi, tekanan header kukus | 21 bar(a) (214,9 °C); AUTO |
| LIC-113 | Level air ketel sisi cangkang R-101 (LT-113) | LV-113 air umpan ketel masuk (FO) | Laju pembentukan kukus, tekanan suplai BFW | 50 %; AUTO |
| PIC-103 | Tekanan R-101 dan efluen (PT-103) | PV-103 di S-107 (FO) | Laju umpan, tekanan sisi Area 2 | 14,7 bar(a); AUTO |
| TIC-109 | Suhu keluaran E-102, S-107 (TT-109) | TV-109 pada aliran balik air pendingin (FO) | Laju dan suhu efluen, suhu suplai air pendingin | 89 °C; AUTO |

## 3. Sistem Keselamatan Interlock Darurat (SIS / ESD)

- **Trip high-high suhu reaktor (TSHH-102):** tiga elemen suhu TE-102A/B/C yang terpisah dari loop TIC-101 (independensi SIS, IEC 61511) di-voting 2oo3 di logic solver SIS. Setpoint high-high dan target SIL ditetapkan dari HAZOP/LOPA (PSTF 2); nilai 320 °C pada revisi sebelumnya adalah data contoh.

- **Aksi interlock 1:** menutup katup shut-off darurat XV-102 (fail-closed, solenoid XY-102 de-energize) pada line umpan masuk R-101 (S-104, 6"-ME-10-1004-A3A-IH) dalam waktu kurang dari 2 detik; alarm XA-102 tampil di HMI.

- **Aksi interlock 2:** menghentikan motor pompa umpan P-101A/B dalam waktu kurang dari 1 detik untuk memutus suplai reaktan.

## 4. Antarmuka dengan Area 2 dan Area 3

- **Batas lingkup: kendali tekanan, refluks, dan kemurnian kolom distilasi 1 berada di lingkup firma Area 2 dan tidak dirinci di FDS Area 1 (keputusan PM, LOG-014/015).**

- **Antarmuka Area 1: efluen S-107 (dua fase, 89 °C, 10,4 bar(a); HMB) keluar battery limit** melalui line 3"-EFF-10-1007-A1A-PP. Suhunya dikendalikan TIC-109 (TT-109) yang memodulasi katup air pendingin TV-109 (fail-open) pada E-102. Tekanan R-101 dijaga 14,7 bar(a) oleh PIC-103 (PT-103) melalui katup tekanan balik PV-103 (fail-open) di S-107 sebelum batas Area 2, yang mengambil sekitar 3,8 bar. Kondisi antarmuka S-107 ini disetujui PM dan dikonfirmasi firma Area 2 (20 Des 2026).

- **Antarmuka Area 3:** daur ulang S-114 (2.234,7 kg/jam, 25,3 °C; HMB 15,5 bar(a)) masuk T-101 melalui line 1-1/2"-ME-10-1014-A1A-NI. Karena T-101 beroperasi sekitar 16,7 bar(a), Area 3 perlu mengirim S-114 pada tekanan minimal sekitar 16,9 bar(a) (Bab 1.1); firma Area 3 mengonfirmasi pada 13 Des 2026 bahwa S-114 dikirim pada 1.550 kPa (15,5 bar(a)), 25,3 °C, 2.234,73 kg/jam (69,30 kmol/jam; 2,84 m³/jam), sama dengan HMB, sehingga tekanannya kurang sekitar 1,4 bar. Keputusan PM (20 Des 2026): pompa booster daur ulang pada S-114 dipasang di sisi Area 1 (URS TBD-08) [TBD PSTF 2: sizing pompa, tag, dan revisi P&ID]. Area 1 tidak mengendalikan laju S-114; perubahannya diserap LIC-105.

## 5. Urutan Start-up

Urutan berikut disusun pada tingkat konseptual (FEED) untuk beban nominal HMB. Pada awal start-up, S-114 belum tersedia karena Area 3 baru beroperasi setelah Area 2 menerima S-107, sehingga umpan reaktor semula hanya berasal dari S-102.

| **No** | **Langkah** | **Kondisi izin (permissive)** | **Mode kontroler** |
| :--- | :--- | :--- | :--- |
| 1 | Pemeriksaan awal: tidak ada alarm aktif di HMI, XV-102 tertutup, udara instrumen, N2, minyak panas (E-101), air umpan ketel (R-101), dan air pendingin (E-102) tersedia, blok PSV-101 dan PSV-102 terbuka, jalur flare siap | Sistem SIS siap [LINGKUP PSTF 2] | Semua MAN |
| 2 | T-101 ditekan ke 16,7 bar(a) dengan blanket N2 (PIC-116). Salah satu P-101A/B dijalankan dari tangki OSBL (HS-115A/B, status YL-115A/B) dan T-101 diisi hingga level 50% (LT-105, dikonfirmasi LG-105) dengan LV-105 tertutup. FIC-101 (S-102, discharge P-101A/B) tidak di bawah laju minimum desain 0,5 × normal ≈ 4.160 kg/jam (Bab 1.1). Urutan P-101A/B lalu T-101 sesuai P&ID Rev 1 (TBD-07 ditutup) | PI-107 dan PI-108A/B normal (lokal), PI-106 sekitar 16,7 bar(a), level T-101 di atas LAL-105 (25 %) | FIC-101 MAN, LIC-105 MAN, PIC-116 AUTO |
| 3 | XV-102 dibuka [reset SIS: LINGKUP PSTF 2], lalu LIC-105 dialihkan ke AUTO sehingga LV-105 mengalirkan metanol ke E-101. PIC-103 (SP 14,7 bar(a)) dan TIC-109 (SP 89 °C) dialihkan ke AUTO | Level T-101 stabil pada setpoint, tidak ada trip SIS [LINGKUP PSTF 2], Area 2 siap menerima S-107 | LIC-105 AUTO, PIC-103 AUTO, TIC-109 AUTO |
| 4 | Sisi cangkang R-101 diisi air umpan ketel (LIC-113 AUTO, SP 50 %). Pemanasan bertahap hingga TT-104 mencapai 250 °C (HMB S-104, beban E-101 4.726 kW): TIC-104 pada MAN, operator membuka TV-104 bertahap, lalu TIC-104 dialihkan ke AUTO pada SP 250 °C. Laju pemanasan [TBD PSTF 2: data vendor katalis]. Metode pemanasan awal reaktor [TBD PSTF 2: disiplin proses dan HAZOP] | Aliran melalui E-101 terbentuk, level sisi cangkang R-101 di atas LAL-113 (30 %), TAH-104 tidak aktif | TIC-104 MAN lalu AUTO, LIC-113 AUTO, TIC-101 MAN |
| 5 | Stabilisasi suhu bed: profil TE-101/TT-101 dipantau, pembuangan panas R-101 aktif melalui PIC-111 (AUTO, SP 21 bar(a), suhu didih 214,9 °C) dan LIC-113 | TT-104 stabil di sekitar 250°C, tidak ada lonjakan suhu bed | TIC-101 MAN, FIC-101 MAN, PIC-111 AUTO, LIC-113 AUTO |
| 6 | Laju umpan dinaikkan bertahap dari laju minimum (langkah 2) menuju 8.321 kg/jam (HMB S-102). Kenaikan per langkah 10 % laju normal (sekitar 830 kg/jam); langkah berikutnya diambil setelah TT-101 stabil dalam ±1,5 °C dari 250 °C (URS-012) | Suhu bed stabil | FIC-101 AUTO (setpoint lokal) |
| 7 | Transfer ke kaskade | TT-101 dalam ±1,5 °C dari 250°C (URS-012) selama minimal 3 × konstanta waktu termal R-101 [perkiraan awal sekitar 95 menit (τth ≈ 31 menit, Laporan PSTF 1 subbab 1.2.5); asumsi TBD-05, dikonfirmasi vendor katalis di PSTF 2], FIC-101 stabil dalam ±2,0% (URS-011) | TIC-101 AUTO, FIC-101 CAS |
| 8 | Penerimaan S-114 dari Area 3 setelah Area 3 stabil. Laju S-103 bergeser bertahap menuju ±10.553 kg/jam dan komposisinya berubah. LIC-105 dan TIC-101 menyerap gangguan ini | Koordinasi dengan Area 3 | Mode operasi normal |

## 6. Operasi Normal

### 6.1 Setpoint Operasi per Loop

Nilai acuan adalah beban nominal HMB DWSIM (ekstraksi 2026-11-03, galat neraca massa per unit maksimum 0,027 %; cek ulang 20 Des 2026: neraca pabrik 0,034 %).

| **Loop** | **Variabel** | **Setpoint / nominal** | **Toleransi** | **Rentang alat (MII)** | **Sumber** |
| :--- | :--- | :--- | :--- | :--- | :--- |
| FIC-101 | Laju umpan segar S-102 | 8.321 kg/jam (261,65 kmol/jam) | ±2,0 % | 0–11.000 kg/jam (FE-101 di S-102, CALC_ISO5167 rev 2.0) | HMB S-102, URS-011 |
| TIC-101 | Suhu bed R-101 | 250 °C | ±1,5 °C | 0–500 °C | HMB S-105, URS-012 |
| TIC-104 | Suhu keluaran E-101 (S-104) | 250 °C | ±2,0 °C (seperti TIC-109) | 0–400 °C | HMB S-104 |
| PIC-103 | Tekanan efluen R-101 | 14,7 bar(a) | ±0,5 bar | 0–25 bar(a) | HMB S-105, URS-013 |
| TIC-109 | Suhu keluaran E-102 | 89 °C | ±2,0 °C | 0–200 °C | HMB S-107, URS-014 |
| LIC-105 | Level T-101 | 50 % | ±10 % (kendali level rata-rata) | 0–100 % | URS-015 |
| PIC-116 | Tekanan T-101 | 16,7 bar(a) | ±0,5 bar (seperti PIC-103) | 0–25 bar(a) | Bab 1.1, URS-015 |
| PIC-111 | Tekanan kukus sisi cangkang R-101 | 21 bar(a) (suhu didih 214,9 °C) | ±0,3 bar (suhu didih ±0,7 °C) | 0–40 bar(a) | Laporan Tabel 3.2 (TBD-05) |
| LIC-113 | Level air ketel sisi cangkang R-101 | 50 % | ±5 % | 0–100 % | Instrument Index |

Pada operasi normal, TIC-101 berada pada AUTO dan FIC-101 pada CAS; LIC-105, PIC-116, TIC-104, PIC-111, LIC-113, PIC-103, dan TIC-109 berada pada AUTO. Satu pompa P-101A/B beroperasi dan yang lain siaga (status YL-115A/B). Tekanan R-101 dijaga PIC-103 dan dilindungi PSV-101; tekanan T-101 dijaga PIC-116 dan dilindungi PSV-102 (set 19 barg).

### 6.2 Batas Operasi Aman

Sesuai arahan Bimbingan 6, sensor suhu reaktor berfungsi sebagai indikator dengan penanda batas alarm. Batas suhu bed R-101 (TT-101) ditetapkan lewat WO-031 dan diterima dosen pada Bimbingan 8 (19 Nov 2026): L 240 °C (10 °C di bawah titik operasi 250 °C; semula 250 °C, diubah dan disetujui dosen 13 Des 2026), H 360 °C (di bawah suhu adiabatik 371 °C), HH 400 °C (batas deaktivasi katalis, Turton). Batas L semula sama dengan setpoint TIC-101 sehingga akan aktif pada operasi normal; karena itu L diturunkan ke 240 °C, di luar pita kendali ±1,5 °C (prinsip manajemen alarm ISA-18.2). Batas TT-104, LT-105, PT-103, PT-106, dan LT-113 ditetapkan PM pada Rev 0.5.1 (13 Des 2026) dengan aturan yang sama: batas berada di luar pita toleransi Tabel 6.1 dan cukup jauh dari batas desain agar operator sempat bertindak. TT-104 memakai SP ±10 °C seperti TT-101. LAL/LAH-105 25/75 % memberi sekitar 5,6 menit sebelum T-101 kosong atau penuh pada laju normal (hold-up 11,3 menit pada level 50 %, D 1,4 × 2,8 m; CALC_ASME_VIII_Vessel 1.0). PAH-106 17,5 bar(a) berada di bawah 90 % set PSV-102, hubungan yang dipakai sebagai contoh di API 520 Bagian I dan API 521 (bukan kewajiban kode). Alarm H PT-103 15,5 bar(a) memerlukan set PSV-101 minimal sekitar 16,1 barg; nilai 16,1 barg dipakai sebagai asumsi sizing PSV-101 (Bab 1.1) dan dikonfirmasi pada TBD-01 (PSTF 2). LAL-113 30 % sengaja lebih awal dari LAL-105 karena kehilangan air ketel berarti kehilangan pendinginan R-101; waktu respons operator dihitung setelah ukuran steam drum tersedia. ISA-18.2 tidak memberi angka batas, sehingga nilai ini keputusan proyek dan diverifikasi ulang pada rasionalisasi alarm PSTF 2.

| **Instrumen** | **L** | **H** | **HH** |
| :--- | :--- | :--- | :--- |
| TT-101 (bed R-101) | TAL-101: 240 °C | TAH-101: 360 °C | TAHH-101: 400 °C (batas katalis); trip TSHH-102 terpisah [LINGKUP PSTF 2] |
| TT-104 (keluaran E-101) | TAL-104: 240 °C | TAH-104:  260 °C | — |
| LT-105 (level T-101) | LAL-105:  25 % | LAH-105: 75 % | — |
| PT-103 (tekanan R-101) | — | H: 15,5 bar(a) (set PSV-101 16,1 barg, asumsi; TBD-01, PSTF 2) | — |
| PT-106 (tekanan T-101) | — | PAH-106: 17,5 bar(a) = 16,5 barg (sekitar 87 % set PSV-102 19 barg) | — |
| PDT-112 (ΔP unggun R-101) | — | PDAH-112: +25 kPa di atas unggun bersih (URS-013) | — |
| LT-113 (level air ketel R-101) | LAL-113: 30 % | — | — |

Sebagai referensi, suhu adiabatik bila pembuangan panas hilang adalah ≈ 371 °C (Bab 1, Persamaan 1.2). Angka ini bukan setpoint HH. Prioritas alarm (Master Alarm Database Rev 0): Class 1 TAHH-101 dan XA-102; Class 2 TAH-101, TAH-104, LAL-105, LAL-113, alarm H PT-103, dan PAH-106; Class 3 TAL-101, TAL-104, LAH-105, dan PDAH-112. Prioritas ini diverifikasi ulang pada rasionalisasi alarm PSTF 2.

### 6.3 Tanggapan terhadap Gangguan Umum

| **Gangguan** | **Tanggapan sistem kendali** | **Tindakan operator** |
| :--- | :--- | :--- |
| Suhu bed naik di atas setpoint | TIC-101 menurunkan setpoint FIC-101 sehingga FV-101 menutup dan panas reaksi berkurang (arah aksi diverifikasi pada simulasi dinamik) | Periksa PIC-111 dan LIC-113 (pembuangan panas sisi cangkang R-101) |
| Perubahan laju atau komposisi S-114 (HMB: 0,9034 metanol, 0,0411 air, 0,0556 DME fraksi mol) | LIC-105 mengatur LV-105 menjaga level, TIC-101 mengompensasi perubahan suhu bed | Pantau TT-101 dan TT-109, koordinasi dengan Area 3 |
| Suhu keluaran E-102 menyimpang | TIC-109 memodulasi TV-109 | Periksa suhu dan laju air pendingin |
| TAH-104 aktif | TIC-104 menutup TV-104 sehingga laju minyak panas ke E-101 berkurang | Periksa TT-104, TV-104, dan suhu suplai minyak panas |
| LAL-105 aktif | — | Periksa pompa P-101A/B (YL-115A/B), FV-101, dan posisi LV-105 |
| Pompa P-101 yang beroperasi berhenti (YL-115A/B hilang) | Laju S-102 turun; LIC-105 menutup LV-105 bertahap saat level T-101 turun | Jalankan pompa siaga lewat HS-115A/B; bila gagal, turunkan beban |
| Tekanan T-101 menyimpang atau PAH-106 aktif | PIC-116 membuka PV-116A (N2) bila tekanan turun atau PV-116B (vent ke flare) bila naik; PSV-102 terbuka pada 19 barg | Periksa suplai N2, tekanan kirim S-114, serta PT-106 dibanding PT-116 |
| LAL-113 aktif | LIC-113 membuka LV-113 | Periksa suplai air umpan ketel; bila level terus turun, kurangi laju umpan |
| PDAH-112 aktif | — | Periksa fouling unggun katalis dan rencanakan pemeriksaan katalis |

## 7. Urutan Shutdown Normal & Shutdown Darurat

**7.1** **Shutdown** **Normal (Terencana)**

- Area 2 dan Area 3 diberi tahu bahwa S-107 akan berhenti dan S-114 akan berhenti.

- TIC-101 dan FIC-101 dialihkan ke MAN, lalu laju umpan diturunkan bertahap [TBD PSTF 2: disiplin proses].

- TIC-104 dialihkan ke MAN dan TV-104 ditutup bertahap sehingga pemanasan E-101 berhenti; TT-104 dipantau hingga turun.

- Pembuangan panas R-101 (PIC-111, LIC-113) dan air pendingin E-102 (TIC-109) dipertahankan sampai TT-101 berada di bawah ambang aman [TBD PSTF 2: disiplin proses].

- Umpan reaktor diisolasi dengan menutup XV-102 [TBD PSTF 2: perintah penutupan normal].

- FV-101 ditutup, P-101A/B dihentikan (HS-115A/B), LV-105 ditutup, dan T-101 diisolasi atau dikosongkan sesuai prosedur [TBD PSTF 2: disiplin proses].

- Depresurisasi dan pengurasan R-101 [TBD PSTF 2: disiplin proses].

**7.2** **Shutdown** **Otomatis oleh SIS**

Logika SIS, matriks Cause & Effect, dan alarm trip dirinci pada PSTF 2 (HAZOP dan LOPA). Rujukan indikatif ke Cause_and_Effect_Matrix_ESD:

| **Pemicu** | **Aksi** | **Waktu respons** |
| :--- | :--- | :--- |
| TSHH-102 (TE-102A/B/C, voting 2oo3, setpoint HH [TBD PSTF 2: HAZOP/LOPA]) | XV-102 menutup, XY-102 de-energize | < 2 detik |
| TSHH-102 | P-101A/B berhenti | < 1 detik |
| TSHH-102 | XA-102 tampil di HMI | < 1 detik |

**7.3** **Posisi Aman Katup Kendali**

| **Katup** | **Posisi aman** | **Dampak proses** |
| :--- | :--- | :--- |
| FV-101 | Tertutup (FC) | Umpan segar terhenti |
| LV-105 | Tertutup (FC) | Aliran T-101 menuju E-101 terhenti, level T-101 naik |
| TV-109 | Terbuka (FO) | Air pendingin E-102 maksimum, suhu S-107 turun |
| TV-104 | Tertutup (FC) | Minyak panas ke E-101 terhenti, suhu S-104 turun |
| PV-103 | Terbuka (FO) | Tekanan balik hilang, tekanan R-101 turun menuju tekanan Area 2 |
| PV-111 | Terbuka (FO) | Kukus dilepas, tekanan sisi cangkang dan suhu pendingin turun (pendinginan maksimum) |
| LV-113 | Terbuka (FO) | Air umpan ketel maksimum, sisi cangkang tidak kering |
| PV-116A | Tertutup (FC) | N2 tidak masuk T-101 |
| PV-116B | Tertutup (FC) | Vent tertutup; tekanan lebih ditangani PSV-102 (19 barg) |

## 8. Catatan Inkonsistensi (Re-audit 2026-11-03) dan Status hingga Rev 1

- Batas kemurnian 99,99% (Bab 4) berbeda dengan alarm AAL-201 = 99,90% dan DME.md (> 99,9%). Status Rev 0.5: di luar lingkup Area 1 (kemurnian produk ada di Area 2). Status Rev 0: batas mengikuti RFP, > 99,99 % mol (keputusan PM 20 Des 2026); Alarm DB dan DME.md sudah disesuaikan, AAL-201 tetap milik Area 2.

- Satu kontroler TIC-101 disebut memantau dua titik (keluaran heater dan bed reaktor); kaskade perlu didefinisikan dengan tag terpisah. Status Rev 0.5: selesai; TIC-101 (bed) dan TIC-104 (keluaran E-101) kini loop terpisah.

- Tag peralatan belum mengikuti tag_map.csv (REAC-01, C-01 vs RC-01, CSCOL-01 di DWSIM). Status Rev 0.5: selesai (tag_map.csv FINAL, LOG-016).

- TSHH-101 dirujuk di Bab 3 tetapi belum ada di Master Instrument Index. Status Rev 0.5: selesai; trip memakai TSHH-102 (TE-102A/B/C, 2oo3).

- Lingkup Area 1 (keputusan PM 2026-11-03) berakhir di S-107 ke Area 2 (distilasi 1), ditambah recycle masuk S-114 dari Area 3 (distilasi 2). Bab 4 (kolom C-01) berada di lingkup Area 2 dan perlu dikeluarkan atau diubah menjadi deskripsi antarmuka. Tag peralatan mengikuti tag_map.csv (FINAL, LOG-016): R-101 (sebelumnya REAC-01), E-101 pemanas umpan (sebelumnya HEATER-01), E-102, P-101 (sebelumnya PUMP-01); penggantian di Bab 2 dan 3 sudah diterapkan. Status Rev 0.5: selesai; Bab 4 kini deskripsi antarmuka Area 2 dan Area 3.

- Status Rev 0.5.1 (keputusan PM, 13 Des 2026): batas alarm TAL/TAH-104 240/260 °C, LAL/LAH-105 25/75 %, alarm H PT-103 15,5 bar(a), PAH-106 17,5 bar(a), dan LAL-113 30 % ditetapkan (Bab 6.2); toleransi TIC-104 ±2,0 °C, LIC-105 ±10 %, PIC-116 ±0,5 bar, PIC-111 ±0,3 bar, dan LIC-113 ±5 % ditetapkan (Tabel 6.1); langkah kenaikan laju start-up 10 % laju normal (Bab 5 langkah 6). Nilai ini keputusan proyek dan diverifikasi ulang pada rasionalisasi alarm PSTF 2. Masih terbuka: laju pemanasan dan metode pemanasan awal R-101 (data vendor katalis, disiplin proses); durasi stabilisasi start-up (minimal 3 × konstanta waktu termal R-101, angka menunggu TBD-05); setpoint TSHH-102 dan target SIL (HAZOP/LOPA, PSTF 2); konfirmasi tekanan kirim S-114 minimal sekitar 16,9 bar(a) dengan firma Area 3; set PSV-101 (TBD-01) yang menjadi syarat alarm H PT-103; serta rincian shutdown Bab 7.1 (disiplin proses).

- Status Rev 0.5.2 (13 Des 2026): penandaan TBD dipisah menjadi [TBD sebelum G2] dan [TBD PSTF 2], selaras dengan Laporan PSTF 1 Bab 2. Sebelum G2: konfirmasi tekanan kirim S-114 minimal sekitar 16,9 bar(a) dengan firma Area 3, serta durasi stabilisasi start-up yang menunggu volume reaktor dan massa katalis (TBD-05). Lingkup PSTF 2: laju dan metode pemanasan awal R-101, setpoint TSHH-102 dan target SIL, set PSV-101 (TBD-01), serta rincian shutdown Bab 7.1. Tidak ada nilai desain yang berubah.

- Status Rev 0.5.3 (13 Des 2026): durasi stabilisasi start-up (Bab 5 langkah 7, TBD-05) diisi perkiraan awal sekitar 95 menit = 3 × τth, dengan τth ≈ 31 menit dari unggun ±32,5 m³ dan ±28,6 t katalis (kinetika orde satu Turton pada 250 °C isotermal, densitas curah 880 kg/m³, UA 20,9 kW/K; Laporan PSTF 1 subbab 1.2.5). Angka ini asumsi dan dikonfirmasi vendor katalis pada PSTF 2. Sebelum G2 tinggal konfirmasi tekanan kirim S-114 dengan firma Area 3. Nilai desain lain tidak berubah. Status Rev 0.5.4 (13 Des 2026): konfirmasi Area 3 diterima (S-114 15,5 bar(a), kurang sekitar 1,4 bar dari kebutuhan T-101); pompa booster daur ulang S-114 diusulkan untuk PSTF 2 (keputusan PM), sehingga tidak ada lagi butir [TBD sebelum G2].
- Status Rev 0 (20 Des 2026): FDS difinalkan dan disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng. Rujukan diselaraskan dengan URS Rev 1, PFD Rev 0, BFD Rev 0, Master Instrument Index 59 tag, dan Master Alarm Database Rev 0.6; keputusan antarmuka S-107 dan S-114 dicatat di Bab 1 dan 4. Butir [TBD PSTF 2] yang tersisa: laju dan metode pemanasan awal R-101, setpoint TSHH-102 dan target SIL, set PSV-101 (TBD-01), rincian shutdown Bab 7.1, serta pompa booster S-114. Nilai desain tidak berubah.
- Status Rev 1 (21 Des 2026): revisi tindak lanjut audit lintas dokumen LOG-147 yang disetujui. Rujukan diperbarui ke URS Rev 2, PFD dan P&ID Rev 1 (IFC), BFD Rev 1, LEG Rev 3, IDX Rev 2, DBS Rev 2, EST Rev 2, dan Master Alarm Database Rev 0; hasil sizing awal LOG-144 dicatat di Bab 1.1; set PSV-101 16,1 barg dipakai sebagai asumsi proyek sehingga alarm H PT-103 berlaku (Bab 6.2); alarm H PT-103 dan PAH-106 masuk Class 2; hold-up T-101 disamakan dengan perhitungan bejana (11,3 menit). Butir [TBD PSTF 2] yang tersisa sama dengan Rev 0, dengan set PSV-101 (TBD-01) kini berupa konfirmasi asumsi. Setpoint, batas alarm, dan toleransi tidak berubah.

## 9. Log Revisi

| **Rev** | **Tanggal** | **Penulis** | **Deskripsi** |
| :--- | :--- | :--- | :--- |
| 0.1 | 2026-11-02 | RG (PM) | Draf awal. |
| 0.2 | 2026-11-03 | RG (PM) | Status Draft dan catatan inkonsistensi (LOG-004). |
| 0.3 | 2026-11-03 | RG (PM) | Dipindah dari repo ke Google Docs sebagai master; ditambah kerangka Bab 1 dan Bab 5 sampai 7 (LOG-010). |
| 0.4 | 2026-11-04 | RG (PM) | Tag Bab 2-3 diselaraskan dengan Draf P&ID PID-IC-DME-REA-001 Rev B dan Master Instrument Index: FCV-101 jadi FV-101, TSHH-101 jadi TSHH-102 (TE-102A/B/C 2oo3), ESDV-101 jadi XV-102/XY-102/XA-102; setpoint trip 320 °C diganti TBD (HAZOP/LOPA); Bab 4 diubah menjadi deskripsi antarmuka Area 2 (LOG-036). Perlu review PIC (AL). |
| 0.4.1 | 2026-11-26 | RG (PM) | Bab 6.2: batas suhu bed R-101 TAL/TAH/TAHH-101 = 250/360/400 °C dari WO-031 (Ihsan), diterima dosen pada Bimbingan 8 (19 Nov 2026). Batas lain tetap [TBD] (LOG-086). Perubahan Bab 5–7 oleh AL (WO-024) dicatat PIC pada Rev 0.5. |
| 0.4.2 | 2026-12-13 | RG (PM) | Bab 1.1 Basis Sizing Instrumen ditambahkan (faktor laju, basis dP orifice dan katup, Kv FV-101/LV-105, aturan rentang transmitter) dengan nilai lama dan baru. T-101: desain dan set PSV-102 19 barg, operasi sekitar 16,7 bar(a); Bab 5 langkah 2 diubah dari 15,5 ke 16,7 bar(a). Disetujui PM. |
| 0.5 | 2026-12-13 | RG (PM) | Rev 0.5 untuk review PM, diselaraskan dengan PFD/P&ID Rev E dan Master Instrument Index 57 tag (LOG-105). Bab 1: batas sistem, antarmuka, rujukan, dan singkatan diisi. Bab 2: TIC-104 dipisah dari TIC-101 dan ditambah Tabel 2.1 daftar loop (CV, MV, DV). Bab 3 dan 7: pompa menjadi P-101A/B. Bab 4: ditambah antarmuka Area 3 (S-114). Bab 5: start-up diperbarui (XV-102 dibuka sebelum LV-105 mengalir, PIC-111 dan LIC-113, laju minimum 0,5 × normal). Bab 6: ditambah PIC-116, PIC-111, LIC-113, alarm PAH-106, PDAH-112, LAL-113, serta gangguan pompa, tekanan T-101, air ketel, dan fouling. Bab 7.3: ditambah posisi aman TV-104, PV-103, PV-111, LV-113, PV-116A/B. Bab 8: status Rev 0.5 dan daftar hal terbuka. Isi Bab 5 sampai 7 dari AL (WO-024) dipertahankan dan diperbarui. Perlu review PM. |
| 0.5.1 | 2026-12-13 | RG (PM) | Batas alarm dan toleransi yang semula TBD ditetapkan (keputusan PM): Tabel 6.1 toleransi TIC-104 ±2,0 °C, LIC-105 ±10 %, PIC-116 ±0,5 bar, PIC-111 ±0,3 bar, LIC-113 ±5 %; Bab 6.2 TAL/TAH-104 240/260 °C, LAL/LAH-105 25/75 %, alarm H PT-103 15,5 bar(a) (syarat set PSV-101 TBD-01), PAH-106 17,5 bar(a), LAL-113 30 %, beserta dasarnya. Bab 5: permissive LAL-105/LAL-113, langkah kenaikan laju 10 % laju normal, kriteria stabilisasi 3 × konstanta waktu termal (angka menunggu TBD-05). Bab 8 butir 6: status Rev 0.5.1 dan sisa hal terbuka. Instrument Index kolom SETPOINT_ALARM disamakan. |
| 0.5.2 | 2026-12-13 | RG (PM) | Penandaan TBD dipisah menjadi [TBD sebelum G2] dan [TBD PSTF 2], selaras dengan Laporan PSTF 1 Bab 2; status di Bab 8 butir 7. Tidak ada nilai desain yang berubah. |
| 0.5.3 | 2026-12-13 | RG (PM) | Bab 5 langkah 7: durasi stabilisasi start-up (TBD-05) diisi perkiraan awal sekitar 95 menit (3 × τth, τth ≈ 31 menit; unggun ±32,5 m³, ±28,6 t katalis; Laporan PSTF 1 subbab 1.2.5), ditandai asumsi yang dikonfirmasi vendor katalis di PSTF 2. Bab 8 butir 8 ditambahkan. Nilai desain lain tidak berubah. |
| 0.5.4 | 2026-12-13 | RG (PM) | Konfirmasi Area 3 dicatat di Bab 1, 1.1 dan 4: S-114 dikirim pada 1.550 kPa (15,5 bar(a)), 25,3 °C, 2.234,73 kg/jam, sama dengan HMB, kurang sekitar 1,4 bar dari kebutuhan T-101 (16,9 bar(a)). Keputusan PM: pompa booster daur ulang pada S-114 diusulkan dan dirancang di PSTF 2. Butir [TBD sebelum G2] habis (Bab 8 butir 8). Nilai desain lain tidak berubah. Editorial 19-12-2026 (LOG-117): nomor dokumen diganti dari FDS-IC-DME-2026-001 menjadi FDS-IC-DME-REA-001 dan rujukan gambar menjadi PFD-IC-DME-REA-001 dan PID-IC-DME-REA-001 sesuai aturan penomoran PRO-IC-DME-GEN-001; isi teknis tidak berubah. |

| 0 | 2026-12-20 | Altaf Ramadhan Parvez | Terbitan pertama (Rev 0, IFU) menurut skema revisi PRO-IC-DME-GEN-001 Bagian 5; Rev 0.1 sampai 0.5.4 adalah draf. Disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng., diperiksa PM Rahul Ghulam Hidayatulloh. Rujukan diselaraskan dengan URS Rev 1, PFD Rev 0 (IFC), BFD Rev 0, DBS Rev 0, LEG Rev 2, Master Instrument Index 59 tag, dan Master Alarm Database Rev 0.6. Bab 1 dan 4: keputusan PM 20 Des 2026 (S-107 dikonfirmasi Area 2; pompa booster S-114 di sisi Area 1, PSTF 2). Bab 2: alarm TAL/TAH-104. Bab 6: cek ulang neraca 0,034 % dan prioritas alarm. Bab 8: catatan kemurnian DME ditutup (RFP > 99,99 % mol) dan status Rev 0. Nilai desain tidak berubah. |
| 1 | 2026-12-21 | Altaf Ramadhan Parvez | Revisi tindak lanjut audit lintas dokumen LOG-147 (LOG-148), disetujui Dosen Pembimbing Thomas Oka Pratama, S.T., M.Eng., diperiksa PM Rahul Ghulam Hidayatulloh. Rujukan diselaraskan dengan URS Rev 2, PFD dan P&ID Rev 1 (IFC), BFD Rev 1, LEG Rev 3, IDX Rev 2, DBS Rev 2, EST Rev 2, dan Master Alarm Database Rev 0. Bab 1.1: hasil sizing awal LOG-144 (katup, PSV, T-101). Bab 2 dan 5: rujukan P&ID Rev 1. Bab 6: CALC_ISO5167 2.0, asumsi set PSV-101 16,1 barg untuk alarm H PT-103, alarm H PT-103 dan PAH-106 di Class 2, hold-up T-101 11,3 menit. Bab 8: status Rev 1. Log revisi: penulis draf ditulis RG (PM). Setpoint dan batas alarm tidak berubah. |