#!/usr/bin/env python3
"""Cálculos inmobiliarios para México. Sin dependencias.
  calc_mx.py hipoteca --precio 3000000 --enganche-pct 20 --tasa 10.5 --anios 20
  calc_mx.py renta --precio 3000000 --renta-mensual 15000 [--vacancia-pct 8 --gastos-pct 15 --predial-anual 3000 --mantenimiento-mensual 0]
  calc_mx.py costos --precio 3000000 [--pct 6]
  calc_mx.py score --comparables 70 --renta 55 --colonia 75 --inversion 60 --mercado 65
Salida JSON. Los porcentajes de gastos son supuestos: verifícalos con datos locales."""
import argparse, json

def pago(monto, tasa_anual_pct, anios):
    i = tasa_anual_pct / 100 / 12
    n = anios * 12
    return monto / n if i == 0 else monto * i / (1 - (1 + i) ** -n)

def hipoteca(a):
    enganche = a.precio * a.enganche_pct / 100
    monto = a.precio - enganche
    m = pago(monto, a.tasa, a.anios)
    return {"precio": a.precio, "enganche": round(enganche), "monto_credito": round(monto),
            "tasa_anual_pct": a.tasa, "plazo_anios": a.anios, "mensualidad": round(m),
            "total_pagado_credito": round(m * a.anios * 12),
            "intereses_totales": round(m * a.anios * 12 - monto),
            "ingreso_minimo_sugerido_30pct": round(m / 0.30)}

def renta(a):
    bruta = a.renta_mensual * 12
    vac = bruta * a.vacancia_pct / 100
    efectiva = bruta - vac
    gastos = efectiva * a.gastos_pct / 100 + a.predial_anual + a.mantenimiento_mensual * 12
    noi = efectiva - gastos
    out = {"renta_bruta_anual": round(bruta), "vacancia": round(vac), "gastos": round(gastos),
           "ingreso_neto_anual": round(noi),
           "rendimiento_bruto_pct": round(bruta / a.precio * 100, 2),
           "cap_rate_pct": round(noi / a.precio * 100, 2),
           "renta_equilibrio_sin_credito": round((a.predial_anual + a.mantenimiento_mensual * 12) / 12 / ((1 - a.vacancia_pct/100) * (1 - a.gastos_pct/100)))}
    if a.tasa:
        h = hipoteca(argparse.Namespace(precio=a.precio, enganche_pct=a.enganche_pct, tasa=a.tasa, anios=a.anios))
        flujo = noi / 12 - h["mensualidad"]
        capital = h["enganche"] + a.precio * a.costos_pct / 100
        out.update({"mensualidad": h["mensualidad"], "flujo_mensual_con_credito": round(flujo),
                    "capital_invertido": round(capital),
                    "retorno_sobre_capital_pct": round(flujo * 12 / capital * 100, 2)})
    return out

def costos(a):
    return {"precio": a.precio, "pct_supuesto": a.pct, "gastos_cierre_estimados": round(a.precio * a.pct / 100),
            "nota": "Supuesto. ISAI, notario y RPP varían por estado y municipio: verificar."}

def score(a):
    w = {"comparables": .25, "renta": .20, "colonia": .20, "inversion": .20, "mercado": .15}
    s = sum(getattr(a, k) * v for k, v in w.items())
    g = [(85, "A+", "Compra fuerte"), (70, "A", "Compra"), (55, "B", "Observar"), (40, "C", "Precaución"), (25, "D", "No conviene"), (0, "F", "Evitar")]
    grado, senal = next((x[1], x[2]) for x in g if s >= x[0])
    orden = ["A+", "A", "B", "C", "D", "F"]
    if a.tope and orden.index(a.tope) > orden.index(grado):
        grado = a.tope; senal = next(x[2] for x in g if x[1] == grado) + " (tope por bandera roja legal)"
    return {"score": round(s, 1), "grado": grado, "senal": senal}

p = argparse.ArgumentParser()
sp = p.add_subparsers(dest="cmd", required=True)
h = sp.add_parser("hipoteca"); h.add_argument("--precio", type=float, required=True); h.add_argument("--enganche-pct", type=float, default=20); h.add_argument("--tasa", type=float, required=True); h.add_argument("--anios", type=int, default=20)
r = sp.add_parser("renta"); r.add_argument("--precio", type=float, required=True); r.add_argument("--renta-mensual", type=float, required=True)
r.add_argument("--vacancia-pct", type=float, default=8); r.add_argument("--gastos-pct", type=float, default=15); r.add_argument("--predial-anual", type=float, default=0); r.add_argument("--mantenimiento-mensual", type=float, default=0)
r.add_argument("--tasa", type=float); r.add_argument("--enganche-pct", type=float, default=20); r.add_argument("--anios", type=int, default=20); r.add_argument("--costos-pct", type=float, default=6)
c = sp.add_parser("costos"); c.add_argument("--precio", type=float, required=True); c.add_argument("--pct", type=float, default=6)
s = sp.add_parser("score")
for k in ["comparables", "renta", "colonia", "inversion", "mercado"]: s.add_argument("--" + k, type=float, required=True)
s.add_argument("--tope", choices=["A+", "A", "B", "C", "D", "F"])
a = p.parse_args()
print(json.dumps({"hipoteca": hipoteca, "renta": renta, "costos": costos, "score": score}[a.cmd](a), ensure_ascii=False, indent=2))
