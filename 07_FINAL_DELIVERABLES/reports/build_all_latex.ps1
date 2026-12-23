# =====================================================================
# build_all_latex.ps1 — Kompilasi seluruh 7 dokumen final PSTF 1 (LaTeX -> PDF)
# Jalankan dari mana saja: powershell -ExecutionPolicy Bypass -File .\build_all_latex.ps1
# Urutan: 6 dokumen terkendali dulu, lalu Laporan (Lampiran A menyisipkan PDF
# dokumen terkendali per halaman, makro \sisiphalaman). Skrip berhenti bila pdflatex gagal;
# log kompilasi disimpan di folder _logs (tidak dihapus).
# =====================================================================
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$dest = "d:\rahul\CAPSTONE_DME_AREA1\07_FINAL_DELIVERABLES_PDF"
$logs = Join-Path $root "_logs"
New-Item -ItemType Directory -Force -Path $dest, $logs | Out-Null

function Invoke-Pdflatex([string]$jobname, [string]$texfile) {
  for ($p = 1; $p -le 3; $p++) {
    pdflatex -interaction=nonstopmode -halt-on-error "-jobname=$jobname" $texfile | Out-Null
    if ($LASTEXITCODE -ne 0) {
      Copy-Item -Force "$jobname.log" (Join-Path $logs "$jobname.log") -ErrorAction SilentlyContinue
      throw "pdflatex GAGAL pada $jobname (pass $p). Lihat $logs\$jobname.log"
    }
  }
  Copy-Item -Force "$jobname.log" (Join-Path $logs "$jobname.log")
  $warn = (Select-String -Path "$jobname.log" -Pattern "LaTeX Warning|undefined" | Measure-Object).Count
  Write-Host ("    OK, {0} warning (lihat _logs\{1}.log)" -f $warn, $jobname)
}

# 1..5. FDS Master & 4 Dokumen Terkendali ISO
$docs = @(
  "FDS-IC-DME-REA-001_Master_Rev0",
  "URS-IC-DME-REA-001_Rev1",
  "FDS-IC-DME-REA-001_Terkendali_Rev0",
  "IDX-IC-DME-REA-001_Rev1",
  "EST-IC-DME-REA-001_Rev1",
  "DBS-IC-DME-REA-001_Rev0",
  "DBS-IC-DME-REA-001_Rev1",
  "URS-IC-DME-REA-001_Rev2",
  "FDS-IC-DME-REA-001_Terkendali_Rev1",
  "FDS-IC-DME-REA-001_Master_Rev1",
  "IDX-IC-DME-REA-001_Rev2",
  "EST-IC-DME-REA-001_Rev2",
  "DBS-IC-DME-REA-001_Rev2"
)
Push-Location (Join-Path $root "dokumen_terkendali")
try {
  $idx = 1
  foreach ($d in $docs) {
    Write-Host "=== [$idx/7] Mengompilasi $d ===" -ForegroundColor Cyan
    Invoke-Pdflatex $d "$d.tex"
    Copy-Item -Force "$d.pdf" (Join-Path $dest "$d.pdf")
    Remove-Item -Force "$d.aux","$d.log","$d.toc","$d.out" -ErrorAction SilentlyContinue
    $idx++
  }
} finally { Pop-Location }

# 7. Laporan PSTF 1 (menyisipkan PDF dokumen terkendali di Lampiran A)
Write-Host "=== [7/7] Mengompilasi Laporan PSTF 1 ===" -ForegroundColor Cyan
Push-Location (Join-Path $root "laporan_pstf1")
try {
  Invoke-Pdflatex "Laporan_PSTF1_Kelompok1_Area1_DME" "laporan_pstf1.tex"
  Copy-Item -Force "Laporan_PSTF1_Kelompok1_Area1_DME.pdf" (Join-Path $dest "Laporan_PSTF1_Kelompok1_Area1_DME.pdf")
  Remove-Item -Force *.aux,*.log,*.toc,*.lof,*.lot,*.out -ErrorAction SilentlyContinue
} finally { Pop-Location }

Write-Host "`nSelesai! Seluruh 7 PDF final tersimpan di: $dest" -ForegroundColor Green
Get-ChildItem $dest -Filter *.pdf | Select-Object Name, Length, LastWriteTime | Format-Table -AutoSize
