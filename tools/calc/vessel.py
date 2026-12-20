"""
vessel.py — Sizing awal bejana tekan horizontal (T-101) menurut ASME BPVC Section VIII Div. 1 (LOG-144).

1. Volume: hold-up minimum (menit) pada fraksi level operasi; volume shell + dua head elipsoidal 2:1
   (V_head = pi D^3 / 24).
2. Tebal shell silinder UG-27(c)(1): t = P R / (S E - 0,6 P) + CA, R = jari-jari dalam kondisi terkorosi.
3. Tebal head elipsoidal 2:1 UG-32(c): t = P D / (2 S E - 0,2 P) + CA, D = diameter dalam terkorosi.
4. MAWP balik dari tebal nominal, tekanan uji hidrostatik UG-99(b) = 1,3 MAWP (rasio tegangan 1), massa.
Tekanan hitung = tekanan desain + tekanan statik cairan penuh (rho g D).
"""
from __future__ import annotations

import math

from common import Result, check, load_inputs, start_result

STD = "ASME BPVC Section VIII Div. 1"
REQUIRED = {
    "q_m": "Laju keluar normal", "rho": "Densitas cair", "holdup_min": "Hold-up minimum",
    "level_frac": "Fraksi level operasi", "D": "Diameter dalam", "L": "Panjang T/T",
    "P_design": "Tekanan desain", "T_design": "Suhu desain", "S": "Tegangan izin", "E": "Efisiensi sambungan",
    "CA": "Korosi", "t_nom": "Tebal pelat nominal", "rho_steel": "Densitas baja",
}


def shell_t(P: float, R: float, S: float, E: float) -> float:
    return P * R / (S * E - 0.6 * P)


def head_t(P: float, D: float, S: float, E: float) -> float:
    return P * D / (2 * S * E - 0.2 * P)


def run(path, hmb) -> Result:
    doc, p = load_inputs(path, hmb, REQUIRED)
    res = start_result(doc, p)
    s = res.status
    D, L = p["D"].value, p["L"].value  # m
    CA, tn = p["CA"].value, p["t_nom"].value  # mm
    S, E = p["S"].value, p["E"].value  # MPa, -
    rho = p["rho"].value

    # 1. Volume dan hold-up
    qv = p["q_m"].value / rho  # m3/h
    V_shell = math.pi / 4 * D ** 2 * L
    V_head = math.pi * D ** 3 / 24
    V_tot = V_shell + 2 * V_head
    V_req = qv * p["holdup_min"].value / 60 / p["level_frac"].value
    t_hold = V_tot * p["level_frac"].value / qv * 60
    res.add("VOLUME", "Laju volumetrik keluar", "q_v", qv, "m3/h", "q_m / rho", s)
    res.add("VOLUME", "Volume dibutuhkan", "V_req", V_req, "m3", "q_v x t_hold / fraksi level", s)
    res.add("VOLUME", "Volume shell", "V_s", V_shell, "m3", "pi D^2 L / 4", s)
    res.add("VOLUME", "Volume satu head 2:1", "V_h", V_head, "m3", "pi D^3 / 24", s)
    res.add("VOLUME", "Volume total", "V", V_tot, "m3", "V_s + 2 V_h", s)
    res.add("VOLUME", "Hold-up aktual pada level operasi", "t", t_hold, "min", "V x fraksi / q_v", s)
    res.add("VOLUME", "Rasio L/D", "L/D", L / D, "-", "informasi (drum horizontal lazim 2-5)", s)
    check(res, "Volume total >= volume dibutuhkan", V_tot >= V_req, f"{V_tot:.2f} vs {V_req:.2f} m3", "FDS §1.1 (hold-up)")

    # 2-3. Tebal
    P_stat = rho * 9.81 * D / 1e6  # MPa
    P = p["P_design"].value / 10 + P_stat  # barg -> MPa
    Rc = D * 1000 / 2 + CA
    Dc = D * 1000 + 2 * CA
    ts = shell_t(P, Rc, S, E)
    th = head_t(P, Dc, S, E)
    res.add("TEBAL", "Tekanan statik cairan penuh", "P_st", P_stat, "MPa", "rho g D", s)
    res.add("TEBAL", "Tekanan hitung", "P", P, "MPa(g)", "P_desain + P_st", s)
    res.add("TEBAL", "Tebal shell (tanpa CA)", "t_s", ts, "mm", "UG-27(c)(1): P R / (S E - 0,6 P)", s)
    res.add("TEBAL", "Tebal shell dibutuhkan", "t_s+CA", ts + CA, "mm", "+ CA", s)
    res.add("TEBAL", "Tebal head 2:1 (tanpa CA)", "t_h", th, "mm", "UG-32(c): P D / (2 S E - 0,2 P)", s)
    res.add("TEBAL", "Tebal head dibutuhkan", "t_h+CA", th + CA, "mm", "+ CA; tambah toleransi forming dari fabrikator", s)
    check(res, "Shell: tebal nominal >= dibutuhkan", tn >= ts + CA, f"{tn:g} vs {ts + CA:.2f} mm", f"{STD} UG-27")
    check(res, "Head: tebal nominal >= dibutuhkan", tn >= th + CA, f"{tn:g} vs {th + CA:.2f} mm", f"{STD} UG-32")
    check(res, "Tebal minimum 1,5 mm (tanpa CA)", tn - CA >= 1.5, f"{tn - CA:g} mm", f"{STD} UG-16(b)")
    check(res, "Rentang validitas UG-27 (P <= 0,385 S E)", P <= 0.385 * S * E, f"{P:.3f} vs {0.385*S*E:.2f} MPa", STD)

    # 4. MAWP, hidrotes, massa
    t = tn - CA
    mawp_s = S * E * t / (Rc + 0.6 * t)
    mawp_h = 2 * S * E * t / (Dc + 0.2 * t)
    mawp = min(mawp_s, mawp_h) - P_stat
    res.add("MAWP", "MAWP shell (puncak bejana)", "", (mawp_s - P_stat) * 10, "bar(g)", "UG-27 dibalik, minus statik", s)
    res.add("MAWP", "MAWP head (puncak bejana)", "", (mawp_h - P_stat) * 10, "bar(g)", "UG-32 dibalik, minus statik", s)
    res.add("MAWP", "MAWP bejana", "MAWP", mawp * 10, "bar(g)", "minimum shell/head", s)
    res.add("MAWP", "Tekanan uji hidrostatik", "P_T", 1.3 * mawp * 10, "bar(g)", "UG-99(b): 1,3 MAWP (rasio S = 1)", s)
    check(res, "MAWP >= tekanan desain", mawp * 10 >= p["P_design"].value,
          f"{mawp*10:.2f} vs {p['P_design'].value:g} bar(g)", STD)
    tm = tn / 1000
    Dm = D + tm
    m_shell = math.pi * Dm * tm * L * p["rho_steel"].value
    m_heads = 2 * 1.084 * Dm ** 2 * tm * p["rho_steel"].value
    res.add("MASSA", "Massa shell", "", m_shell, "kg", "pi D_m t L rho", s)
    res.add("MASSA", "Massa dua head", "", m_heads, "kg", "2 x 1,084 D_m^2 t rho (luas head 2:1)", s)
    res.add("MASSA", "Massa kosong (tanpa nozzle/sadel)", "", m_shell + m_heads, "kg", "+10-15 % untuk nozzle/sadel", s)
    res.add("MASSA", "Massa operasi", "", m_shell + m_heads + V_tot * p["level_frac"].value * rho, "kg",
            "+ cairan pada level operasi", s)
    res.add("KESIMPULAN", "Hasil", "", "PASS" if res.passed else "FAIL", "",
            "Sizing awal; nozzle (UG-37), sadel (Zick), MDMT (UCS-66) dan PWHT dikaji fabrikator", s)
    return res
