# -*- coding: utf-8 -*-
"""Membangun project slide FigCraft Evaluasi PSTF 1 (format sama dengan project skripsi:
slides/project/deck.json + deck.css + slides/*.html) dan ekspor HTML statis untuk PDF.
Gaya: template UGM skripsi (biru UGM, emas, krem, Poppins). Angka bersumber dari
Laporan PSTF 1 final (LOG-170)."""
import json, os, re, shutil

ROOT = os.path.dirname(os.path.abspath(__file__))
SL = os.path.join(ROOT, "slides")
PJ = os.path.join(SL, "project")
TPL_CSS = r"D:\rahul\Project Skripsi\skripsi-ml\docs\bimbingan\B9_2026-12-04\slides\project\deck.css"
TITLE = "Evaluasi PSTF 1 - Kelompok 1 Area 1 DME"
BAND = "PSTF 1 · KELOMPOK 1 AREA 1 · "

EXTRA_CSS = """
/* Tambahan untuk PSTF 1: gambar teknik dan daftar */
.fig { background:#FFFFFF; border:2px solid var(--line); border-radius:16px; padding:10px; display:flex; align-items:center; justify-content:center; overflow:hidden; }
.fig img { display:block; max-width:100%; max-height:100%; }
.cap { font-size:22px; color:var(--soft); line-height:1.35; }
.side { display:flex; flex-direction:column; gap:18px; }
.mini { background:var(--white); border:2px solid var(--line); border-left:10px solid var(--gold); border-radius:14px; padding:14px 20px; font-size:23px; line-height:1.38; }
.mini b { color:var(--navy); }
ul.pts { font-size:27px; line-height:1.45; padding-left:34px; display:flex; flex-direction:column; gap:10px; }
ul.pts li::marker { color:var(--gold); }
table.t.sm { font-size:22px; }
table.t.sm th, table.t.sm td { padding:8px 16px; }
td.r, th.r { text-align:right !important; }
"""

slides = []  # (id, html)

def light(sid, band, title, body, note):
    return sid, f'''<section id="{sid}" class="light" data-transition="fade">
<div class="band-l"></div>
<div class="band-r"></div>
<p class="band-txt">{BAND}{band}</p>
<p class="band-pg">{{PG}}</p>
<div class="head">
<h2>{title}</h2>
<div class="rule"></div>
</div>
{body}
<aside>{note}</aside>
</section>'''

def drawing(sid, band, title, img, side, note):
    # slide gambar teknik: judul ringkas, gambar A3 besar kiri, catatan kanan
    return sid, f'''<section id="{sid}" class="light" data-transition="fade" style="padding:72px 96px 120px;gap:20px">
<div class="band-l"></div>
<div class="band-r"></div>
<p class="band-txt">{BAND}{band}</p>
<p class="band-pg">{{PG}}</p>
<div class="head" style="gap:10px">
<h2 style="font-size:52px">{title}</h2>
<div class="rule" style="width:900px;height:6px"></div>
</div>
<div class="row" style="flex:1;min-height:0">
<div class="fig" style="width:1270px;height:820px;flex:none"><img src="project/assets/{img}" alt="{title}"></div>
<div class="side" style="flex:1">{side}</div>
</div>
<aside>{note}</aside>
</section>'''

# 1 Sampul
slides.append(("cover", '''<section id="cover" class="dark" data-transition="fade" style="justify-content:flex-end;align-items:flex-end">
<div class="gold-bar"></div>
<p style="position:absolute;left:128px;top:120px;width:1500px;font-size:26px;letter-spacing:3px;color:#E8EEF5">DEPARTEMEN TEKNIK NUKLIR DAN TEKNIK FISIKA · UNIVERSITAS GADJAH MADA</p>
<div style="display:flex;flex-direction:column;align-items:flex-end;gap:20px;width:1500px">
<h2 style="font-size:52px;font-weight:700;color:#F9F8F3;text-align:right;line-height:1.15">Evaluasi PSTF 1 · Presentasi Tender</h2>
<h1 style="font-size:60px;font-weight:700;color:#F2C200;text-align:right;line-height:1.15">Perancangan Sistem Instrumentasi dan Kontrol Area Reaktor (Area 1) Pabrik Dimethyl Ether</h1>
<div style="width:1000px;height:6px;background:linear-gradient(90deg, #F2C200 0%, #6B6B5E 100%)"></div>
<p style="font-size:28px;letter-spacing:2px;color:#E8EEF5;text-align:right">Dokumen lelang KAK-IC-DME-2026-001<br>Dosen Pembimbing: Dr. Thomas Oka Pratama, S.T., M.Eng.</p>
<p style="font-size:26px;color:#E8EEF5;text-align:right;line-height:1.55">Kelompok 1 Area 1 · Rahul Ghulam Hidayatulloh (PM) · Heidi Falina Brilian<br>Jonathan Pangihutan Michael Siahaan · Ihsaan Zauhair Tsaqif Prawira · Altaf Ramadhan Parvez</p>
</div>
<aside>Pembuka (Rahul, PM): firma I&amp;C Area 1 menanggapi RFP KAK-IC-DME-2026-001. Tiga hal yang dievaluasi: PFD, Draf P&amp;ID, dan kesimpulan tekno-ekonomi.</aside>
</section>'''))

# 2 Ringkasan
slides.append(light("ringkas", "RINGKASAN", "Ringkasan Penawaran Firma I&amp;C Area 1", '''<p class="lead">FEED sistem I&amp;C seksi reaktor R-101: reaksi dehidrasi metanol menjadi DME yang eksotermik, dijaga stabil jauh dari suhu adiabatiknya.</p>
<div class="row">
<div class="stat anim" style="--i:0"><p class="num">7 dokumen</p><p class="cap">terkendali disetujui Dosen Pembimbing (URS, FDS, PFD, P&amp;ID, Index, EST, Design Basis)</p></div>
<div class="stat anim" style="--i:1"><p class="num">59 tag · 29 I/O</p><p class="cap">instrumen pada P&amp;ID Rev 1 dan Master Instrument Index Rev 2</p></div>
<div class="stat anim" style="--i:2"><p class="num">USD 655.641</p><p class="cap">CAPEX I&amp;C; OPEX I&amp;C USD 48.702 per tahun</p></div>
<div class="stat anim" style="--i:3"><p class="num">NPV 1,26 juta</p><p class="cap">USD (i = 10 %), IRR 18,2 % · Area 1 layak bersyarat</p></div>
</div>
<p class="callout">Kesimpulan: <b>layak bersyarat</b>. Biaya sistem kontrol kecil; risiko utama proyek adalah <b>selisih harga DME dan metanol</b>.</p>''',
"Rahul: angka kunci seluruh presentasi. Sumber: Ringkasan Eksekutif Laporan."))

# 3 Lingkup dan tantangan
slides.append(light("lingkup", "KONSEPTUALISASI", "Lingkup Area 1 dan Tantangan Proses", '''<div class="row">
<div class="big anim" style="--i:0;background:#0B3D6B;border-radius:20px;padding:24px 28px"><p class="num" style="font-size:60px">250 °C</p><p class="cap">suhu operasi unggun R-101 pada 14,7 bar(a)</p></div>
<div class="big anim" style="--i:1;background:#0B3D6B;border-radius:20px;padding:24px 28px"><p class="num" style="font-size:60px">± 371 °C</p><p class="cap">suhu adiabatik bila pendinginan gagal (potensi <i>thermal runaway</i>)</p></div>
<div class="big anim" style="--i:2;background:#0B3D6B;border-radius:20px;padding:24px 28px"><p class="num" style="font-size:60px">733 kW</p><p class="cap">panas reaksi dibuang ke kukus sisi cangkang; konversi 80,0 %</p></div>
</div>
<div class="grid2">
<div class="card"><h3>Termasuk lingkup</h3><p class="body">Umpan metanol P-101A/B, drum pencampur T-101, pemanas E-101, reaktor R-101, pendingin efluen E-102 sampai batas Area 2; kendali dasar (DCS), alarm, dan SIS reaktor.</p></div>
<div class="card"><h3>Basis data</h3><p class="body">HMB dari model DWSIM rujukan RFP tanpa perubahan; umpan segar 8.321 kg/jam; standar ISA-5.1, ISO 10628, ISA-18.2, ISA-101, IEC 61511.</p></div>
</div>''',
"Ihsaan: konseptualisasi dan URS. Inti masalah: menjaga reaktor eksotermik di 250 °C, jauh dari 371 °C."))

# 4 BFD
slides.append(drawing("bfd", "BLOCK FLOW DIAGRAM", "BFD Area 1 dan Antarmuka Area 2/3", "bfd.png",
'''<p class="mini"><b>BFD-IC-DME-REA-001 Rev 1</b> (IFU)</p>
<p class="mini">Metanol segar + daur ulang S-114 dari Area 2 masuk ke Area 1.</p>
<p class="mini">Efluen reaktor diserahkan ke seksi distilasi (Area 2/3) setelah didinginkan di E-102.</p>
<p class="mini">Batas lingkup tiap area disepakati lewat PRO-IC-DME-GEN-001.</p>''',
"Ihsaan: posisi Area 1 dalam pabrik dan antarmukanya."))

# 5 PFD
slides.append(drawing("pfd", "PFD", "Process Flow Diagram Area 1 (Rev 1, IFC)", "pfd.png",
'''<p class="mini"><b>PFD-IC-DME-REA-001 Rev 1</b>, ISO 10628, dengan neraca massa dan panas.</p>
<p class="mini"><b>P-101A/B</b>: 1,0 → 15,5 bar(a), 8.321 kg/jam (1 operasi + 1 siaga).</p>
<p class="mini"><b>T-101</b>: drum pencampur bertekanan, 10.553 kg/jam, ± 16,7 bar(a), desain 19 barg, blanket N<sub>2</sub>.</p>
<p class="mini"><b>R-101</b>: 250 °C, 14,7 bar(a), panas dibuang lewat kukus MP.</p>''',
"Ihsaan: alur proses dan neraca massa-panas. PFD sengaja tanpa instrumen; instrumen ada di P&amp;ID."))

# 6 Strategi kendali
slides.append(light("kendali", "STRATEGI KENDALI", "Strategi Kendali Utama (FDS Rev 1)", '''<table class="t sm">
<tr class="h"><th style="width:20%">Loop</th><th style="width:30%">Variabel proses</th><th style="width:50%">Elemen akhir / aksi</th></tr>
<tr class="hl"><td><b>TIC-101 → FIC-101</b></td><td>Suhu unggun R-101 → laju umpan segar S-102</td><td>Kaskade: TIC-101 (master) memberi setpoint FIC-101; FV-101 di keluaran P-101A/B (FC)</td></tr>
<tr><td>LIC-105</td><td>Level drum T-101</td><td>LV-105 di S-103 ke E-101 (FC)</td></tr>
<tr class="alt"><td>PIC-116</td><td>Tekanan blanket N<sub>2</sub> T-101</td><td>Split range PV-116A (N<sub>2</sub> masuk) / PV-116B (vent ke flare)</td></tr>
<tr><td>PIC-111 · LIC-113</td><td>Tekanan kukus dan level air umpan ketel sisi cangkang R-101</td><td>PV-111 (FO) menetapkan suhu pendingin; LV-113 (FO)</td></tr>
<tr class="alt"><td>TIC-104</td><td>Suhu umpan reaktor S-104</td><td>TV-104 di aliran balik minyak panas E-101 (FC)</td></tr>
<tr><td>TIC-109 · PIC-103</td><td>Suhu dan tekanan efluen</td><td>TV-109 air pendingin E-102 (FO); PV-103 (FO) sebelum batas Area 2</td></tr>
</table>
<p class="callout">Kaskade suhu ke laju umpan memotong gangguan aliran sebelum terasa di suhu unggun; panas dibuang lewat tekanan kukus PIC-111.</p>''',
"Altaf: control narrative FDS Rev 1. Sumber: Laporan Tabel 3.2."))

# 7 P&ID
slides.append(drawing("pid", "DRAF P&amp;ID", "Draf P&amp;ID Area 1 (Rev 1, IFC)", "pid.png",
'''<p class="mini"><b>PID-IC-DME-REA-001 Rev 1</b>, ANSI/ISA-5.1, title block A3 TPL-IC-DME-GEN-001 Rev 3.</p>
<p class="mini"><b>59 tag</b> instrumen; <b>29 titik I/O</b> fisik di Master Instrument Index Rev 2.</p>
<p class="mini">Simbol dari library bersama LIB-IC-DME-GEN-001..007 dan legenda LEG-IC-DME-GEN-001 Rev 3 (dipakai Area 1–3).</p>
<p class="mini">Native DWG/DXF ikut diserahkan.</p>''',
"Jonathan: P&amp;ID dan Instrument Index."))

# 8 Keselamatan
slides.append(light("aman", "KESELAMATAN", "Alarm, Interlock, dan Proteksi Tekanan", '''<div class="row">
<div class="step anim" style="--i:0"><h3>Alarm suhu unggun</h3><p class="body">TAL / TAH / TAHH-101 = <b>240 / 360 / 400 °C</b>, diterima Dosen Pembimbing; filosofi alarm ISA-18.2.</p></div>
<div class="step anim" style="--i:1"><h3>Trip SIS TSHH-102</h3><p class="body">TE-102A/B/C dengan <b>voting 2oo3</b>: XV-102 menutup umpan S-104 dan P-101A/B berhenti.</p></div>
<div class="step anim" style="--i:2"><h3>Proteksi tekanan</h3><p class="body">PSV-101 (efluen, set asumsi 16,1 barg) dan PSV-102 pada T-101 (19 barg) dengan sizing awal.</p></div>
</div>
<div class="row">
<div class="soft"><h3>Kenapa 2oo3</h3><p class="body">Satu sensor rusak tidak memicu trip palsu, tetapi dua sensor yang melihat suhu tinggi langsung menghentikan umpan.</p></div>
<div class="soft"><h3>Lanjutan PSTF 2</h3><p class="body">HAZOP/LOPA menentukan target SIL; set PSV-101 dikonfirmasi; logic solver SIS sudah dianggarkan USD 60.000.</p></div>
</div>''',
"Jonathan atau Altaf: lapisan proteksi. TAL-101 240 °C disetujui dosen 13 Des 2026."))

# 9 Dokumen
slides.append(light("dokumen", "DOKUMEN TERKENDALI", "Tujuh Dokumen Terkendali (Lampiran A)", '''<table class="t sm">
<tr class="h"><th style="width:34%">Dokumen</th><th style="width:14%">Status</th><th style="width:30%">Isi</th><th style="width:22%">Penyusun</th></tr>
<tr><td>A.1 URS-IC-DME-REA-001 Rev 2</td><td>IFU</td><td>Kebutuhan pengguna</td><td>Ihsaan</td></tr>
<tr class="alt"><td>A.2 FDS-IC-DME-REA-001 Rev 1</td><td>IFU</td><td>Desain fungsional dan control narrative</td><td>Altaf</td></tr>
<tr><td>A.3 PFD-IC-DME-REA-001 Rev 1</td><td>IFC</td><td>PFD + neraca massa dan panas, A3</td><td>Ihsaan</td></tr>
<tr class="alt"><td>A.4 PID-IC-DME-REA-001 Rev 1</td><td>IFC</td><td>P&amp;ID ISA-5.1, A3, 59 tag</td><td>Jonathan</td></tr>
<tr><td>A.5 IDX-IC-DME-REA-001 Rev 2</td><td>IFU</td><td>Instrument Index dan I/O List</td><td>Jonathan</td></tr>
<tr class="alt"><td>A.6 EST-IC-DME-REA-001 Rev 2</td><td>IFU</td><td>Estimasi CAPEX dan OPEX I&amp;C</td><td>Heidi</td></tr>
<tr><td>A.7 DBS-IC-DME-REA-001 Rev 2</td><td>IFU</td><td>I&amp;C Design Basis</td><td>Rahul</td></tr>
</table>
<p class="callout">Semua bernomor seragam JENIS-IC-DME-SEKSI-NNN (PRO-IC-DME-GEN-001) dan disetujui Dosen Pembimbing; format asli DOCX, XLSX, DWG ikut diserahkan.</p>''',
"Rahul: struktur serahan; laporan sendiri hanya merangkum lampiran ini (arahan koordinator P13)."))

# 10 CAPEX
slides.append(light("capex", "TEKNO-EKONOMI", "CAPEX Sistem I&amp;C (Bottom-Up, EST Rev 2)", '''<div class="row" style="gap:32px">
<table class="t sm" style="width:1060px;flex:none">
<tr class="h"><th>Komponen</th><th class="r">USD</th></tr>
<tr><td>Perangkat lapangan (transmitter, 9 katup kendali, ESDV, PSV)</td><td class="r">146.578</td></tr>
<tr class="alt"><td>DCS (35 I/O = 29 + 20 % cadangan)</td><td class="r">182.550</td></tr>
<tr><td>Logic solver SIS</td><td class="r">60.000</td></tr>
<tr class="alt"><td>Pemasangan dan komisioning (40 % perangkat)</td><td class="r">58.631</td></tr>
<tr><td>Kabel, <i>junction box</i>, <i>marshalling</i></td><td class="r">48.000</td></tr>
<tr class="alt"><td>Jasa rekayasa I&amp;C 15 % + kontingensi 15 %</td><td class="r">159.882</td></tr>
<tr class="hl"><td><b>Total CAPEX I&amp;C</b></td><td class="r"><b>655.641</b></td></tr>
</table>
<div class="side" style="flex:1">
<div class="stat"><p class="num">Rp 11,84 M</p><p class="cap">setara total CAPEX I&amp;C</p></div>
<div class="stat"><p class="num">28 %</p><p class="cap">porsi terbesar: DCS</p></div>
<div class="stat"><p class="num">48.702</p><p class="cap">OPEX I&amp;C, USD per tahun</p></div>
</div>
</div>
<p class="lead">Harga referensi Dosen Koordinator (Des 2026); ketelitian setara AACE Class 3–4, naik ke Class 2 setelah penawaran vendor di DED.</p>''',
"Heidi: estimasi biaya. Sumber: Laporan Tabel 4.1."))

# 11 Kelayakan
slides.append(light("layak", "TEKNO-EKONOMI", "Kelayakan Area 1 (Kasus Dasar)", '''<div class="row">
<div class="stat anim" style="--i:0"><p class="num">USD 2,07 juta</p><p class="cap">CAPEX Area 1 (faktorial: Towler-Sinnott, CEPCI 2023, Lang 4,74)</p></div>
<div class="stat anim" style="--i:1"><p class="num">USD 390.694</p><p class="cap">arus kas bersih Area 1 per tahun (porsi α = 1/3 margin pabrik)</p></div>
<div class="stat anim" style="--i:2"><p class="num">NPV 1,26 juta</p><p class="cap">USD pada i = 10 %, umur 20 tahun</p></div>
<div class="stat anim" style="--i:3"><p class="num">IRR 18,2 %</p><p class="cap">di atas BI-Rate 5,75 % dan i 10 %; payback 5,3 tahun (informasi)</p></div>
</div>
<table class="t sm">
<tr class="h"><th style="width:60%">Indikator pabrik</th><th class="r">USD per tahun</th></tr>
<tr><td>Penjualan DME (560 USD/t)</td><td class="r">26.394.036</td></tr>
<tr class="alt"><td>Biaya metanol (320 USD/t)</td><td class="r">21.302.454</td></tr>
<tr><td>Margin kotor pabrik</td><td class="r">5.091.582</td></tr>
<tr class="alt"><td>OPEX Area 1</td><td class="r">1.306.500</td></tr>
</table>''',
"Heidi: hasil kelayakan. Sumber: Laporan Tabel 4.6."))

# 12 Sensitivitas
slides.append(light("sensitif", "TEKNO-EKONOMI", "Sensitivitas: Risiko Utama adalah Harga Pasar", '''<table class="t sm">
<tr class="h"><th style="width:34%">Parameter</th><th style="width:22%">Nilai</th><th class="r" style="width:24%">NPV (USD)</th><th class="r" style="width:20%">IRR</th></tr>
<tr class="hl"><td>Kasus dasar</td><td>DME 560; metanol 320 USD/t</td><td class="r">1.255.859</td><td class="r">18,2 %</td></tr>
<tr><td>Tingkat diskonto</td><td>5,75 % s.d. 15 %</td><td class="r">2.503.274 s.d. 375.145</td><td class="r">18,2 %</td></tr>
<tr class="alt"><td>Harga DME</td><td>500 USD/t</td><td class="r">−6.769.401</td><td class="r">CF &lt; 0</td></tr>
<tr><td>Harga metanol</td><td>400 USD/t</td><td class="r">−13.857.457</td><td class="r">CF &lt; 0</td></tr>
<tr class="alt"><td>Porsi Area 1 (α)</td><td>0,25 / 0,40</td><td class="r">−2.356.433 / 4.145.693</td><td class="r">– / 35,2 %</td></tr>
<tr><td>Harga Q3 2026</td><td>DME 570; metanol 480 USD/t</td><td class="r">−27.633.230</td><td class="r">CF &lt; 0</td></tr>
</table>
<p class="callout">NPV menjadi nol pada harga DME <b>550,6 USD/t</b>, hanya <b>1,7 %</b> di bawah harga dasar. Terhadap suku bunga, NPV tetap positif dari 5,75 % sampai 15 %.</p>''',
"Heidi: sensitivitas. Sumber: Laporan Tabel 4.7."))

# 13 Kesimpulan
slides.append(light("simpul", "KESIMPULAN", "Kesimpulan: Area 1 Layak Bersyarat", '''<p class="lead">Investasi I&amp;C USD 0,66 juta kecil dibanding margin produk; yang menentukan kelayakan adalah harga pasar.</p>
<div class="row">
<div class="step anim" style="--i:0;padding:30px 34px"><h3>1 · Harga</h3><p class="body">Kontrak metanol jangka panjang atau harga DME diindeks ke metanol, agar rasio harga DME/metanol tetap di atas ± 1,72.</p></div>
<div class="step anim" style="--i:1;padding:30px 34px"><h3>2 · Alokasi</h3><p class="body">Porsi α disepakati bersama Area 2 dan Area 3 berdasarkan CAPEX masing-masing.</p></div>
<div class="step anim" style="--i:2;padding:30px 34px"><h3>3 · Estimasi</h3><p class="body">Naik ke AACE Class 2 dengan penawaran vendor di DED; BoM PSTF 2 tidak melebihi CAPEX I&amp;C USD 655.641.</p></div>
</div>
<div class="row">
<div class="stat"><p class="num">550,6 USD/t</p><p class="cap">harga DME saat NPV = 0 (harga dasar 560 USD/t)</p></div>
<div class="stat"><p class="num">± 1,72</p><p class="cap">rasio harga DME/metanol minimum yang perlu dijaga kontrak</p></div>
<div class="stat"><p class="num">USD 0,66 juta</p><p class="cap">investasi I&amp;C, kecil dibanding margin pabrik USD 5,09 juta per tahun</p></div>
</div>''',
"Rahul: tiga syarat kelayakan dari Bab 4."))

# 14 PSTF 2
slides.append(light("lanjut", "RENCANA PSTF 2", "Butir Terbuka untuk PSTF 2 (DED)", '''<div class="grid2">
<div class="card"><h3>Keselamatan dan proses</h3><p class="body">HAZOP/LOPA dan target SIL; pompa <i>booster</i> daur ulang S-114 (15,5 bar(a)); konfirmasi set PSV-101 (asumsi 16,1 barg); data vendor katalis.</p></div>
<div class="card"><h3>Dokumen DED</h3><p class="body">P&amp;ID final, spesifikasi ISA-20, sizing final, <i>loop diagram</i> ISA-5.4, diagram jaringan, HMI (CODESYS), dan BoM riil.</p></div>
</div>
<div class="row">
<div class="step"><h3>Kunci data</h3><p class="body">Dokumen teknis PSTF 1 dibekukan sebagai basis; perubahan lewat revisi terkendali.</p></div>
<div class="step"><h3>Batas biaya</h3><p class="body">BoM riil diuji terhadap CAPEX I&amp;C USD 655.641.</p></div>
<div class="step"><h3>Koordinasi</h3><p class="body">Antarmuka dan porsi α dengan Area 2 dan Area 3.</p></div>
</div>
<p class="callout">Library simbol dan legenda bersama Area 1–3 sudah tersedia (LIB Rev 1, LEG Rev 3), sehingga gambar PSTF 2 langsung memakai standar yang sama.</p>''',
"Rahul: jembatan ke PSTF 2 sesuai arahan koordinator P14."))

# 15 Penutup
slides.append(("penutup", '''<section id="penutup" class="dark" data-transition="fade" style="justify-content:center;gap:36px">
<div class="gold-bar"></div>
<h2 style="font-size:64px;font-weight:700;color:#F2C200;line-height:1.15;width:1600px">Ringkasan</h2>
<p style="font-size:34px;color:#F9F8F3;line-height:1.5;width:1560px">Reaktor R-101 dijaga di 250 °C dengan <b>kaskade TIC-101 → FIC-101</b> dan dilindungi trip <b>TSHH-102 2oo3</b>; PFD dan Draf P&amp;ID Rev 1 sudah IFC.</p>
<p style="font-size:30px;color:#E8EEF5;line-height:1.5;width:1560px">CAPEX I&amp;C USD 655.641; Area 1 layak bersyarat (NPV USD 1,26 juta, IRR 18,2 %) dengan risiko utama selisih harga DME dan metanol.</p>
<p style="font-size:30px;color:#E8EEF5">Terima kasih. Kami siap menjawab pertanyaan.</p>
<aside>Semua anggota: sesi tanya jawab.</aside>
</section>'''))

# ---- tulis project ----
os.makedirs(os.path.join(PJ, "slides"), exist_ok=True)
css = open(TPL_CSS, encoding="utf-8").read().replace("/* Gaya UGM seperti Bimbingan 5-7: biru UGM, emas, krem, Poppins */",
      "/* Gaya UGM sama dengan template skripsi: biru UGM, emas, krem, Poppins */") + EXTRA_CSS
open(os.path.join(PJ, "deck.css"), "w", encoding="utf-8", newline="\n").write(css)
n = len(slides)
order = []
final = []
for k, (sid, html) in enumerate(slides, 1):
    html = html.replace("{PG}", f"{k} / {n}")
    order.append(sid); final.append(html)
    open(os.path.join(PJ, "slides", sid + ".html"), "w", encoding="utf-8", newline="\n").write(html + "\n")
deck = {"v": 5, "createdOnFiles": {"v": 1, "at": "2026-12-23T10:00:00Z"}, "lists": "css",
        "format": {"v": 1, "shared": ["project/deck.css"]}, "title": TITLE, "cover": "cover", "order": order,
        "sections": {"s1": {"description": "Pembuka dan ringkasan penawaran", "start": "cover"},
                     "s2": {"description": "Konseptualisasi, BFD, PFD", "start": "lingkup"},
                     "s3": {"description": "Strategi kendali, Draf P&ID, keselamatan, dokumen", "start": "kendali"},
                     "s4": {"description": "Tekno-ekonomi dan kesimpulan", "start": "capex"},
                     "s5": {"description": "Rencana PSTF 2 dan penutup", "start": "lanjut"}},
        "faces": {"poppins": {"family": "Poppins", "href": "https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap"}},
        "designSystems": []}
open(os.path.join(PJ, "deck.json"), "w", encoding="utf-8", newline="\n").write(json.dumps(deck, ensure_ascii=False))

# ---- ekspor HTML statis (pola ekspor skripsi: tanpa <aside>, animasi mati) ----
head = ('<!doctype html><html lang="id"><head><meta charset="utf-8"><title>' + TITLE + '</title>\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&display=swap">\n'
        '<style>@page { size:1920px 1080px; margin:0 } html,body { margin:0; padding:0 }\n'
        'section { position:relative; width:1920px; height:1080px; overflow:hidden; page-break-after:always; break-after:page }\n'
        'h1,h2,h3,p,ul,ol { margin:0 } .anim { animation:none !important }\n' + css + '</style></head><body>\n')
body = "\n\n".join(re.sub(r"<aside>.*?</aside>\n?", "", h, flags=re.S) for h in final)
out = os.path.join(SL, "Evaluasi_PSTF1_Kelompok1_Area1_DME.html")
open(out, "w", encoding="utf-8", newline="\n").write(head + body + "\n\n</body></html>\n")
print("slides:", n, "->", out)
