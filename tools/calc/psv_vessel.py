"""
psv_vessel.py — Sizing PSV bejana cair (API 520 Part I / API 521 / API 526), dua skenario (LOG-144):

1. Overfill / blocked outlet cair: laju relief = laju masuk cair maksimum; luas cair API 520 (Kd 0,65,
   overpressure 10 %). Dinilai kredibel bila tekanan shutoff sumber > set pressure.
2. Kebakaran (API 521, drainase memadai): Q = 43 200 F A_w^0,82 [W, m2]; uap = Q / lambda pada tekanan
   relief (overpressure 21 %). Tsat dari korelasi Lee-Kesler, lambda dari Watson (komponen dominan).

Skenario dengan luas terbesar menentukan huruf orifice API 526.
"""
from __future__ import annotations

import math

from fluids.safety_valve import API520_A_g, API520_A_l, API526_A, API526_letters

from common import Result, check, load_inputs, start_result

STD = "API 520 Part I / API 521 / API 526"
REQUIRED = {
    "P_set": "Set pressure", "P_atm": "Tekanan atmosfer", "P_back": "Tekanan balik",
    "W_liq": "Laju relief cair", "rho_liq": "Densitas cair", "op_liq": "Overpressure cair",
    "Kd_liq": "Kd cair", "P_source": "Tekanan shutoff sumber",
    "D_vessel": "Diameter bejana", "L_vessel": "Panjang T/T", "level_frac": "Level cair maksimum",
    "F_env": "Faktor lingkungan", "op_fire": "Overpressure kebakaran",
    "Tc": "Suhu kritis", "Pc": "Tekanan kritis", "omega": "Faktor asentrik", "Tb": "Titik didih normal",
    "dHvap_nb": "Kalor penguapan pada Tb", "MW_v": "BM uap", "Z_v": "Z uap", "k_v": "k uap", "Kd_gas": "Kd gas",
}


def lee_kesler_lnPr(Tr: float, omega: float) -> float:
    f0 = 5.92714 - 6.09648 / Tr - 1.28862 * math.log(Tr) + 0.169347 * Tr ** 6
    f1 = 15.2518 - 15.6875 / Tr - 13.4721 * math.log(Tr) + 0.43577 * Tr ** 6
    return f0 + omega * f1


def tsat_lee_kesler(P: float, Tc: float, Pc: float, omega: float) -> float:
    """Suhu jenuh [K] pada tekanan P (satuan sama dengan Pc), bisection pada Tr 0,3-1."""
    target = math.log(P / Pc)
    lo, hi = 0.3, 0.9999
    for _ in range(100):
        mid = 0.5 * (lo + hi)
        if lee_kesler_lnPr(mid, omega) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi) * Tc


def watson(dH_nb: float, T: float, Tb: float, Tc: float) -> float:
    return dH_nb * ((1 - T / Tc) / (1 - Tb / Tc)) ** 0.38


def wetted_area(D: float, L: float, frac: float) -> float:
    """Luas basah drum horizontal dengan dua head 2:1 (pendekatan: luas head ~1,084 D2 x frac + shell)."""
    theta = 2 * math.acos(1 - 2 * frac)              # sudut basah pada penampang shell
    shell = theta / 2 * D * L                        # busur basah x panjang
    heads = 2 * 1.084 * D ** 2 / 2 * frac            # proporsional fraksi level (pendekatan)
    return shell + heads


def pick(A: float):
    return next(((L, a) for L, a in zip(API526_letters, API526_A) if a >= A), (None, None))


def run(path, hmb) -> Result:
    doc, p = load_inputs(path, hmb, REQUIRED)
    res = start_result(doc, p)
    s = res.status
    Pset = p["P_set"].value
    Patm = p["P_atm"].value
    P2 = p["P_back"].value * 1e5

    # Skenario 1: overfill cair
    P1_l = (Pset * (1 + p["op_liq"].value / 100) + Patm) * 1e5
    m_l = p["W_liq"].value / 3600
    A_l = API520_A_l(m=m_l, rho=p["rho_liq"].value, P1=P1_l, P2=P2, overpressure=p["op_liq"].value / 100,
                     Kd=p["Kd_liq"].value, Kc=1.0, Kw=1.0, Kv=1.0)
    credible = p["P_source"].value > Pset + Patm
    res.add("SKENARIO OVERFILL", "Tekanan relief", "P1", P1_l / 1e5, "bar(a)", "P_set (1 + 10 %) + P_atm", s)
    res.add("SKENARIO OVERFILL", "Kredibilitas", "", "kredibel" if credible else "tidak kredibel", "",
            f"tekanan shutoff sumber {p['P_source'].value:g} bar(a) vs set {Pset + Patm:.2f} bar(a)", s)
    res.add("SKENARIO OVERFILL", "Luas efektif dibutuhkan", "A_l", A_l * 1e6, "mm2", "API 520 Part I §5.9 (cair)", s)

    # Skenario 2: kebakaran
    D, L = p["D_vessel"].value, p["L_vessel"].value
    A_w = wetted_area(D, L, p["level_frac"].value)
    Q = 43200.0 * p["F_env"].value * A_w ** 0.82
    P1_f = Pset * (1 + p["op_fire"].value / 100) + Patm
    Tc, Pc = p["Tc"].value, p["Pc"].value
    Ts = tsat_lee_kesler(P1_f, Tc, Pc, p["omega"].value)
    lam = watson(p["dHvap_nb"].value, Ts, p["Tb"].value, Tc) * 1000 / p["MW_v"].value  # kJ/kg
    m_f = Q / 1000 / lam  # kg/s
    A_f = API520_A_g(m=m_f, T=Ts, Z=p["Z_v"].value, MW=p["MW_v"].value, k=p["k_v"].value, P1=P1_f * 1e5,
                     P2=P2, Kd=p["Kd_gas"].value, Kb=1.0, Kc=1.0)
    res.add("SKENARIO KEBAKARAN", "Luas basah", "A_w", A_w, "m2", "drum horizontal, level maks., head 2:1", s)
    res.add("SKENARIO KEBAKARAN", "Kalor masuk", "Q", Q / 1000, "kW", "API 521 pers. (6): Q = 43 200 F A^0,82 (W)", s)
    res.add("SKENARIO KEBAKARAN", "Tekanan relief", "P1", P1_f, "bar(a)", "P_set (1 + 21 %) + P_atm", s)
    res.add("SKENARIO KEBAKARAN", "Suhu jenuh pada P1", "T_s", Ts - 273.15, "°C", "korelasi Lee-Kesler", s)
    res.add("SKENARIO KEBAKARAN", "Kalor laten pada T_s", "lambda", lam, "kJ/kg", "korelasi Watson (n = 0,38)", s)
    res.add("SKENARIO KEBAKARAN", "Laju relief uap", "W_f", m_f * 3600, "kg/h", "Q / lambda", s)
    res.add("SKENARIO KEBAKARAN", "Luas efektif dibutuhkan", "A_f", A_f * 1e6, "mm2", "API 520 Part I pers. (3)", s)

    gov_A, gov = max((A_l if credible else 0.0, "overfill cair"), (A_f, "kebakaran"))
    letter, A_sel = pick(gov_A)
    res.add("HASIL", "Skenario penentu", "", gov, "", "luas terbesar dari skenario kredibel", s)
    res.add("HASIL", "Huruf orifice API 526", "", letter or "> T", "", "API 526 Tabel 1", s)
    if A_sel:
        res.add("HASIL", "Luas orifice terpilih", "A_sel", A_sel * 1e6, "mm2", "API 526 Tabel 1", s)
        res.add("HASIL", "Margin luas", "", (A_sel / gov_A - 1) * 100, "%", "A_sel / A - 1", s)
    check(res, "Orifice API 526 tersedia (satu katup)", letter is not None, f"A = {gov_A*1e6:.1f} mm2", "API 526")
    check(res, "Tsat di bawah suhu kritis", Ts < Tc, f"T_s {Ts:.1f} K vs Tc {Tc:g} K", "Lee-Kesler")
    res.add("KESIMPULAN", "Hasil", "", "PASS" if res.passed else "FAIL", "",
            "Skenario lain (kegagalan PIC-116 N2, blowby) dikaji HAZOP PSTF 2", s)
    return res
