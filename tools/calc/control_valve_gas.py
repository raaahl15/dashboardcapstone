"""
control_valve_gas.py — Sizing control valve gas/uap menurut IEC 60534-2-1 / ISA-75.01.01 (LOG-144).

Kasus normal, maksimum, dan (opsional) minimum. Laju massa diubah ke laju volumetrik pada 273,15 K dan
1 atm (masukan fluids.size_control_valve_g). Aliran tercekik dilaporkan (tidak dianggap gagal untuk
katup venting ke flare), rasio x dibanding Fgamma xT. Pemilihan badan katup lewat valve_common.
"""
from __future__ import annotations

from fluids.control_valve import size_control_valve_g

from common import Result, check, load_inputs, start_result
from valve_common import KV_TO_CV, select_body

STD = "IEC 60534-2-1 / ISA-75.01.01"
R_GAS = 8.314462618
REQUIRED = {
    "q_m": "Laju alir massa normal", "T1": "Suhu hulu", "P1": "Tekanan hulu", "P2": "Tekanan hilir normal",
    "MW": "Berat molekul", "Z": "Faktor kompresibilitas", "k": "Rasio kalor spesifik", "mu": "Viskositas",
    "flow_factor_max": "Faktor laju desain maksimum", "FL": "Faktor pemulihan tekanan", "Fd": "Valve style modifier",
    "xT": "Faktor rasio beda tekanan", "D": "Diameter dalam pipa", "d_valve": "Ukuran katup",
}


def q_ref(m_kg_s: float, MW: float) -> float:
    """Laju volumetrik pada 273,15 K dan 101325 Pa [m3/s] (gas ideal)."""
    return m_kg_s / MW * 1000.0 * R_GAS * 273.15 / 101325.0


def run(path, hmb) -> Result:
    doc, p = load_inputs(path, hmb, REQUIRED)
    res = start_result(doc, p)
    s = res.status
    T = p["T1"].value + 273.15
    P1 = p["P1"].value * 1e5
    MW, k = p["MW"].value, p["k"].value
    D, d = p["D"].value / 1000.0, p["d_valve"].value / 1000.0
    choked_allowed = bool(p["choked_allowed"].value) if "choked_allowed" in p else False

    cases = [("normal", 1.0, p["P2"].value), ("maksimum", p["flow_factor_max"].value,
                                              p["P2_max"].value if "P2_max" in p else p["P2"].value)]
    if "flow_factor_min" in p:
        cases.append(("minimum", p["flow_factor_min"].value, p["P2_min"].value if "P2_min" in p else p["P2"].value))
    cv = {}
    for label, factor, P2_bar in cases:
        P2 = P2_bar * 1e5
        m = p["q_m"].value * factor / 3600.0
        Q = q_ref(m, MW)
        out = size_control_valve_g(T=T, MW=MW, mu=p["mu"].value / 1000.0, gamma=k, Z=p["Z"].value, P1=P1, P2=P2,
                                   Q=Q, D1=D, D2=D, d=d, FL=p["FL"].value, Fd=p["Fd"].value, xT=p["xT"].value,
                                   full_output=True)
        kv = out["Kv"]
        cv[label] = kv * KV_TO_CV
        x = (P1 - P2) / P1
        x_lim = k / 1.40 * p["xT"].value
        res.add("HASIL", f"Laju massa ({label})", "W", m * 3600, "kg/h", "q_m x faktor", s)
        res.add("HASIL", f"Tekanan hilir ({label})", "P2", P2_bar, "bar(a)", "input", s)
        res.add("HASIL", f"Rasio beda tekanan ({label})", "x", x, "-", "x = (P1 - P2)/P1", s)
        res.add("HASIL", f"Koefisien aliran Kv ({label})", "Kv", kv, "m3/h", f"{STD} pers. (6)-(8)", s)
        res.add("HASIL", f"Koefisien aliran Cv ({label})", "Cv", kv * KV_TO_CV, "US gpm/psi^0.5", "Cv = 1,156 Kv", s)
        res.add("HASIL", f"Rezim aliran ({label})", "", "tercekik" if out["choked"] else "tidak tercekik", "",
                f"x vs Fgamma xT = {x_lim:.3f}", s)
        if choked_allowed:
            res.add("HASIL", f"Catatan choked ({label})", "", "diizinkan", "", "katup venting ke flare; kebisingan dicek vendor", s)
        else:
            check(res, f"Tidak choked ({label})", not out["choked"], f"x = {x:.3f} vs Fgamma xT = {x_lim:.3f}", STD)
    if "cv_per_in2" in p:
        select_body(res, p, cv, s)
    res.add("KESIMPULAN", "Hasil", "", "PASS" if res.passed else "FAIL", "",
            "Kv dan ukuran badan awal; konfirmasi data vendor (Cv rated, xT, kebisingan) pada PSTF 2", s)
    return res
