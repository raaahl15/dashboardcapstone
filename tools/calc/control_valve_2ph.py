"""
control_valve_2ph.py — Sizing awal control valve dua fase (cair + uap) dengan metode jumlah Kv (LOG-144).

IEC 60534-2-1 tidak memuat persamaan dua fase. Untuk sizing awal dipakai pendekatan "sum of Kv":
Kv total = Kv fase cair (laju cair, sifat cair, IEC liquid) + Kv fase uap (laju uap, sifat uap, IEC gas).
Fase cair dianggap jenuh (Pv = P1) sehingga dihitung sebagai aliran flashing/choked; pendekatan ini
konservatif (Kv lebih besar). Fraksi massa uap x = y_molar MW_v / MW_campuran. Konfirmasi dengan
metode vendor (mis. ISA-75.01 Annex dua fase atau perangkat lunak vendor) pada PSTF 2.
"""
from __future__ import annotations

from fluids.control_valve import size_control_valve_g, size_control_valve_l

from common import Result, check, load_inputs, start_result
from control_valve_gas import q_ref
from valve_common import KV_TO_CV, select_body

STD = "IEC 60534-2-1 (per fase) + metode jumlah Kv"
REQUIRED = {
    "q_m": "Laju alir massa total normal", "y_vap": "Fraksi uap molar", "MW_mix": "Berat molekul campuran",
    "T1": "Suhu hulu", "P1": "Tekanan hulu", "P2": "Tekanan hilir",
    "rho_l": "Densitas cair", "mu_l": "Viskositas cair", "MW_l": "Berat molekul cair", "Pc": "Tekanan kritis cair",
    "MW_v": "Berat molekul uap", "Z_v": "Faktor kompresibilitas uap", "k_v": "Rasio kalor spesifik uap",
    "mu_v": "Viskositas uap", "flow_factor_max": "Faktor laju maksimum", "FL": "FL", "Fd": "Fd", "xT": "xT",
    "D": "Diameter dalam pipa", "d_valve": "Ukuran katup",
}


def run(path, hmb) -> Result:
    doc, p = load_inputs(path, hmb, REQUIRED)
    res = start_result(doc, p)
    s = res.status
    T = p["T1"].value + 273.15
    P1, P2 = p["P1"].value * 1e5, p["P2"].value * 1e5
    D, d = p["D"].value / 1000.0, p["d_valve"].value / 1000.0
    x_m = p["y_vap"].value * p["MW_v"].value / p["MW_mix"].value
    res.add("HASIL", "Fraksi massa uap", "x", x_m, "-", "x = y MW_v / MW_campuran", s)

    cases = [("normal", 1.0), ("maksimum", p["flow_factor_max"].value)]
    if "flow_factor_min" in p:
        cases.append(("minimum", p["flow_factor_min"].value))
    cv = {}
    for label, factor in cases:
        m = p["q_m"].value * factor / 3600.0
        m_v, m_l = m * x_m, m * (1 - x_m)
        out_l = size_control_valve_l(rho=p["rho_l"].value, Psat=P1, Pc=p["Pc"].value * 1e5, mu=p["mu_l"].value / 1000,
                                     P1=P1, P2=P2, Q=m_l / p["rho_l"].value, D1=D, D2=D, d=d,
                                     FL=p["FL"].value, Fd=p["Fd"].value, full_output=True)
        out_g = size_control_valve_g(T=T, MW=p["MW_v"].value, mu=p["mu_v"].value / 1000, gamma=p["k_v"].value,
                                     Z=p["Z_v"].value, P1=P1, P2=P2, Q=q_ref(m_v, p["MW_v"].value), D1=D, D2=D, d=d,
                                     FL=p["FL"].value, Fd=p["Fd"].value, xT=p["xT"].value, full_output=True)
        kv = out_l["Kv"] + out_g["Kv"]
        cv[label] = kv * KV_TO_CV
        res.add("HASIL", f"Kv fase cair ({label})", "Kv_l", out_l["Kv"], "m3/h",
                f"laju cair {m_l*3600:.0f} kg/h, Pv = P1 (jenuh, flashing)", s)
        res.add("HASIL", f"Kv fase uap ({label})", "Kv_g", out_g["Kv"], "m3/h",
                f"laju uap {m_v*3600:.0f} kg/h, {'tercekik' if out_g['choked'] else 'tidak tercekik'}", s)
        res.add("HASIL", f"Kv total ({label})", "Kv", kv, "m3/h", "Kv_l + Kv_g", s)
        res.add("HASIL", f"Cv total ({label})", "Cv", kv * KV_TO_CV, "US gpm/psi^0.5", "Cv = 1,156 Kv", s)
    check(res, "Rasio tekanan wajar (P2 < P1)", P2 < P1, f"P1 {P1/1e5:.2f}, P2 {P2/1e5:.2f} bar(a)", STD)
    if "cv_per_in2" in p:
        select_body(res, p, cv, s)
    res.add("KESIMPULAN", "Hasil", "", "PASS" if res.passed else "FAIL", "",
            "Sizing awal dua fase (konservatif); trim anti-erosi/outlet diperbesar dikaji vendor pada PSTF 2", s)
    return res
