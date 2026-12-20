"""
valve_common.py — Pemilihan ukuran badan katup kendali dari Cv hasil sizing (LOG-144).

Aturan FDS-IC-DME-REA-001 Rev 1 §1.1 (disetujui; sama dengan Rev 0):
  * Cv terpasang (rated) >= 1,2 x Cv maksimum;
  * bukaan katup 20-80 % antara laju minimum dan maksimum.
Bukaan dihitung untuk karakteristik equal percentage (rangeability R):
    Cv/Cv_r = R^(x-1)  ->  x = 1 + ln(Cv/Cv_r)/ln R.
Cv rated per ukuran badan memakai aturan praktis Cv_r = k * NPS^2 (k per tipe katup, input ASUMSI);
trim tereduksi dinyatakan dengan faktor trim. Angka ini wajib diganti data vendor pada PSTF 2.
"""
from __future__ import annotations

import math

from common import Result, check

STD = "FDS-IC-DME-REA-001 Rev 1 §1.1"
BODY_NPS = [1.0, 1.5, 2.0, 3.0, 4.0, 6.0, 8.0, 10.0, 12.0]   # badan katup kendali lazim (>= 1")
TRIMS = [1.0, 0.4, 0.16]                                       # trim penuh, tereduksi 40 %, 16 %
KV_TO_CV = 1.156


def nps_label(n: float) -> str:
    return {1.5: '1-1/2"'}.get(n, f'{n:g}"')


def opening(cv: float, cv_r: float, R: float) -> float:
    return 1.0 + math.log(cv / cv_r) / math.log(R)


def select_body(res: Result, p: dict, cv: dict[str, float], s: str) -> dict:
    """Pilih badan+trim terkecil yang memenuhi aturan FDS §1.1. cv = {'normal','maksimum','minimum'}."""
    k = p["cv_per_in2"].value
    R = p["rangeability"].value
    line = p["line_nps"].value if "line_nps" in p else None
    cmax, cnorm, cmin = cv["maksimum"], cv["normal"], cv.get("minimum", cv["normal"])
    cands = [(n, t, k * n * n * t) for n in BODY_NPS for t in TRIMS]
    chosen, fallback = None, None
    for n, t, cvr in cands:
        if cvr < 1.2 * cmax:
            continue
        xmax, xmin = opening(cmax, cvr, R), opening(cmin, cvr, R)
        if fallback is None:
            fallback = (n, t, cvr)
        if xmax <= 0.80 and xmin >= 0.20:
            chosen = (n, t, cvr)
            break
    pick = chosen or fallback
    if pick is None:
        check(res, "Badan katup tersedia", False, f"Cv maks {cmax:.3g} > Cv_r terbesar", STD)
        return {}
    n, t, cvr = pick
    xs = {lab: opening(c, cvr, R) for lab, c in (("minimum", cmin), ("normal", cnorm), ("maksimum", cmax))}
    trim = "penuh" if t == 1.0 else f"tereduksi {t:.0%}"
    res.add("SELEKSI", "Ukuran badan katup terpilih", "NPS", nps_label(n), "in",
            f"Badan terkecil yang memenuhi aturan {STD}; trim {trim}", s)
    res.add("SELEKSI", "Cv rated (equal %)", "Cv_r", cvr, "US gpm/psi^0.5",
            f"Cv_r = {k:g} x NPS^2 x faktor trim {t:g} (aturan praktis, ganti data vendor)", s)
    for lab, x in xs.items():
        res.add("SELEKSI", f"Bukaan ({lab})", "x", x * 100, "%", f"equal percentage R = {R:g}", s)
    check(res, "Cv_r >= 1,2 x Cv maks", cvr >= 1.2 * cmax, f"{cvr:.3g} vs {1.2*cmax:.3g}", STD)
    check(res, "Bukaan 20-80 % (min s.d. maks)", chosen is not None,
          f"{xs['minimum']*100:.0f}-{xs['maksimum']*100:.0f} %", STD)
    if line is not None:
        res.add("SELEKSI", "Ukuran badan dibanding pipa", "", "lebih besar dari pipa (perlu ekspansi/perbesar line)"
                if n > line else ("sama dengan pipa" if n == line else "lebih kecil (reducer, Fp < 1)"), "",
                f"line {nps_label(line)}; Kv dihitung pada Fp = 1, hitung ulang Fp setelah ukuran vendor final", s)
    return {"nps": n, "trim": t, "cv_r": cvr, **{f"x_{k_}": v for k_, v in xs.items()}}
