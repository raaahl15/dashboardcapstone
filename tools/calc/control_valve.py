"""
control_valve.py — Sizing control valve cairan menurut IEC 60534-2-1 / ISA-75.01.01.

Dihitung Kv (dan Cv = 1,156 Kv) pada laju normal (HMB), maksimum dan minimum, beserta cek aliran
tercekik (choked), laminar, dan flashing. Tekanan uap dari persamaan Antoine (input LITERATUR) atau
langsung dari input `Pv` (utilitas: air, minyak panas; LOG-144). Bila input `cv_per_in2` ada, ukuran
badan katup dipilih dengan aturan FDS §1.1 (valve_common.select_body).
"""
from __future__ import annotations

from fluids.control_valve import size_control_valve_l

from common import CalcError, Result, check, load_inputs, start_result
from valve_common import KV_TO_CV, select_body

STD = "IEC 60534-2-1 / ISA-75.01.01"
REQUIRED = {
    "q_m": "Laju alir massa normal", "rho": "Densitas", "mu": "Viskositas", "T1": "Suhu", "P1": "Tekanan hulu",
    "dP": "Beda tekanan desain katup", "flow_factor_max": "Faktor laju desain maksimum",
    "Pc": "Tekanan kritis", "FL": "Faktor pemulihan tekanan cairan", "Fd": "Valve style modifier",
    "D": "Diameter dalam pipa", "d_valve": "Ukuran katup",
}


def antoine_bar(T_K: float, A: float, B: float, C: float) -> float:
    """log10(P/bar) = A - B/(T + C), T dalam K (format NIST WebBook)."""
    return 10 ** (A - B / (T_K + C))


def run(path, hmb) -> Result:
    doc, p = load_inputs(path, hmb, REQUIRED)
    res = start_result(doc, p)
    s = res.status

    T_K = p["T1"].value + 273.15
    if "Pv" in p:
        Psat = p["Pv"].value * 1e5
        src = "input Pv"
    elif all(k in p for k in ("antoine_A", "antoine_B", "antoine_C")):
        Psat = antoine_bar(T_K, p["antoine_A"].value, p["antoine_B"].value, p["antoine_C"].value) * 1e5
        src = "Persamaan Antoine (input LITERATUR)"
    else:
        raise CalcError(f"{path.name}: perlu input Pv atau antoine_A/B/C")
    P1 = p["P1"].value * 1e5
    rho, mu = p["rho"].value, p["mu"].value / 1000.0
    D, d = p["D"].value / 1000.0, p["d_valve"].value / 1000.0
    Pc = p["Pc"].value * 1e5
    res.add("HASIL", "Tekanan uap pada T1", "Pv", Psat / 1e3, "kPa", src, s)

    # Kasus sizing (LOG-105): normal, maksimum, dan opsional minimum. dP katup per kasus boleh berbeda
    # (input dP_max / dP_min dari hidraulik jalur, FDS §1.1); bila tidak diberikan dipakai dP normal.
    cases = [("normal", 1.0, p["dP"].value), ("maksimum", p["flow_factor_max"].value,
                                              p["dP_max"].value if "dP_max" in p else p["dP"].value)]
    if "flow_factor_min" in p:
        cases.append(("minimum", p["flow_factor_min"].value, p["dP_min"].value if "dP_min" in p else p["dP"].value))
    P2_min = None
    cv = {}
    for label, factor, dP_bar in cases:
        P2 = P1 - dP_bar * 1e5
        P2_min = P2 if P2_min is None else min(P2_min, P2)
        Q = p["q_m"].value * factor / 3600.0 / rho  # m3/s
        out = size_control_valve_l(rho=rho, Psat=Psat, Pc=Pc, mu=mu, P1=P1, P2=P2, Q=Q,
                                   D1=D, D2=D, d=d, FL=p["FL"].value, Fd=p["Fd"].value, full_output=True)
        kv = out["Kv"]
        cv[label] = kv * KV_TO_CV
        res.add("HASIL", f"Beda tekanan katup ({label})", "dP", dP_bar, "bar", "input", s)
        res.add("HASIL", f"Laju volumetrik ({label})", "Q", Q * 3600, "m3/h", "q_m / rho", s)
        res.add("HASIL", f"Koefisien aliran Kv ({label})", "Kv", kv, "m3/h", f"{STD} pers. (1)", s)
        res.add("HASIL", f"Koefisien aliran Cv ({label})", "Cv", kv * KV_TO_CV, "US gpm/psi^0.5", "Cv = 1,156 Kv", s)
        res.add("HASIL", f"Faktor rasio tekanan kritis ({label})", "FF", out["FF"], "-", f"{STD} pers. (8)", s)
        res.add("HASIL", f"Reynolds katup ({label})", "Re_v", out["Rev"], "-", f"{STD} pers. (23)", s)
        check(res, f"Tidak choked ({label})", not out["choked"],
              f"dP = {dP_bar} bar vs FL^2 (P1 - FF Pv) = {p['FL'].value**2 * (P1 - out['FF']*Psat)/1e5:.3f} bar", STD)
        check(res, f"Aliran turbulen ({label})", not out["laminar"], f"Re_v = {out['Rev']:.3g}", STD)
    P2 = P2_min
    check(res, "Tidak flashing (P2 > Pv)", P2 > Psat, f"P2 = {P2/1e5:.3f} bar(a), Pv = {Psat/1e5:.4f} bar(a)", STD)
    if "cv_per_in2" in p:
        select_body(res, p, cv, s)
    res.add("KESIMPULAN", "Hasil", "", "PASS" if res.passed else "FAIL", "",
            "Kv dan ukuran badan awal; konfirmasi data vendor (Cv rated, FL, Fd) pada PSTF 2", s)
    return res
