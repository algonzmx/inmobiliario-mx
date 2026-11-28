#!/usr/bin/env python3
"""PDF de análisis inmobiliario en español. Uso: python3 generar_pdf.py datos.json [salida.pdf]
Requiere: pip install reportlab. Ver ejemplos/ejemplo.json para el formato."""
import json, sys
from reportlab.lib.pagesizes import letter
from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, KeepTogether
from reportlab.graphics.shapes import Drawing, Rect, String

AZUL = colors.HexColor("#14365d"); VERDE = colors.HexColor("#1f8a5b"); GRIS = colors.HexColor("#f2f4f7")
def color_score(s): return VERDE if s >= 70 else (colors.HexColor("#d9a400") if s >= 55 else colors.HexColor("#c0392b"))

def main():
    d = json.load(open(sys.argv[1], encoding="utf-8"))
    out = sys.argv[2] if len(sys.argv) > 2 else "analisis-inmobiliario.pdf"
    ss = getSampleStyleSheet()
    H1 = ParagraphStyle("H1", parent=ss["Title"], textColor=AZUL, fontSize=20, alignment=0, spaceAfter=4)
    H2 = ParagraphStyle("H2", parent=ss["Heading2"], textColor=AZUL, fontSize=13, spaceBefore=10, spaceAfter=4)
    B = ParagraphStyle("B", parent=ss["BodyText"], fontSize=9.5, leading=13)
    S = ParagraphStyle("S", parent=B, fontSize=8, textColor=colors.grey)
    def tabla(rows, widths, head=None):
        data = ([head] if head else []) + [[Paragraph(str(c), B) for c in r] for r in rows]
        if head: data[0] = [Paragraph(f"<b>{c}</b>", B) for c in head]
        t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
        st = [("GRID", (0,0), (-1,-1), .3, colors.lightgrey), ("VALIGN", (0,0), (-1,-1), "MIDDLE"),
              ("ROWBACKGROUNDS", (0,1 if head else 0), (-1,-1), [colors.white, GRIS])]
        if head: st.append(("BACKGROUND", (0,0), (-1,0), colors.HexColor("#dce6f2")))
        t.setStyle(TableStyle(st)); return t
    el = []
    if d.get("ejemplo"):
        el.append(Paragraph("<b>EJEMPLO CON DATOS FICTICIOS</b>. En un análisis real cada cifra lleva su fuente y fecha.", ParagraphStyle("E", parent=B, textColor=colors.HexColor("#c0392b"))))
    el += [Paragraph(d["titulo"], H1), Paragraph(f'{d["direccion"]} | {d["fecha"]}', S), Spacer(1, 8)]
    # portada: score
    sc = Drawing(480, 70)
    sc.add(Rect(0, 5, 110, 60, fillColor=color_score(d["score"]), strokeColor=None))
    sc.add(String(55, 30, f'{d["score"]:.0f}', fontSize=30, fillColor=colors.white, textAnchor="middle"))
    sc.add(String(55, 12, f'Grado {d["grado"]}', fontSize=10, fillColor=colors.white, textAnchor="middle"))
    sc.add(String(125, 40, d["senal"][:70], fontSize=11, fillColor=AZUL))
    sc.add(String(125, 22, f'Precio pedido: ${d["precio"]:,.0f} MXN', fontSize=10, fillColor=colors.black))
    el += [sc, Paragraph("Resumen", H2)] + [Paragraph("• " + x, B) for x in d["resumen"]]
    # barras
    el.append(Paragraph("Score por categoría", H2))
    g = Drawing(480, 18 * len(d["categorias"]) + 6)
    n = len(d["categorias"])
    for i, (nom, val, peso) in enumerate(d["categorias"]):
        y = (n - 1 - i) * 18 + 4
        g.add(String(0, y + 3, f"{nom} ({peso}%)", fontSize=9))
        g.add(Rect(170, y, 250, 11, fillColor=GRIS, strokeColor=None))
        g.add(Rect(170, y, 250 * val / 100, 11, fillColor=color_score(val), strokeColor=None))
        g.add(String(428, y + 2, str(val), fontSize=9))
    el.append(g)
    el += [Paragraph("Datos de la propiedad", H2), tabla(d["detalles"], [6*cm, 11*cm])]
    el += [Paragraph("Comparables (precios de oferta)", H2),
           tabla(d["comparables"], [4.3*cm, 2.6*cm, 1.9*cm, 2.3*cm, 2.6*cm, 2.3*cm], ["Propiedad","Precio","Terreno m2","Constr. m2","$/m2 constr.","Publicada"]),
           Paragraph(d["comparables_nota"], S)]
    el += [Paragraph("Renta y flujo", H2), tabla(d["renta_tabla"], [9*cm, 5*cm])]
    el += [Paragraph("Colonia y entorno", H2), tabla(d["colonia_tabla"], [3*cm, 9*cm, 5*cm], ["Tema","Dato","Fuente"])]
    el += [Paragraph("Crédito", H2), tabla(d["credito_tabla"], [5*cm, 3*cm, 3*cm, 6*cm], ["Opción","Tasa","Mensualidad","Nota"])]
    el += [Paragraph("Banderas y pendientes", H2)] + [Paragraph("• " + x, B) for x in d["banderas"]]
    el += [Paragraph("Siguientes pasos", H2)] + [Paragraph(f"{i}. {x}", B) for i, x in enumerate(d["pasos"], 1)]
    if d.get("fuentes"):
        el += [Paragraph("Fuentes (consultadas el " + d["fecha"] + ")", H2)] + [Paragraph("• " + x, S) for x in d["fuentes"]]
    el += [Spacer(1, 10), Paragraph("Apoyo de investigación. No es avalúo ni asesoría legal, fiscal o financiera. Los precios de portales son de oferta. Verificar con valuador, notario y asesor financiero.", S)]
    SimpleDocTemplate(out, pagesize=letter, leftMargin=2*cm, rightMargin=2*cm, topMargin=1.6*cm, bottomMargin=1.6*cm).build(el)
    print(out)
main()
