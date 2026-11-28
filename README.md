# Inmobiliario MX — análisis de propiedades para México

Versión México del flujo "analyze" del repo zubair-trabzada/ai-realestate-claude (MIT). Misma idea: 5 análisis en paralelo, score 0-100, aviso para portal y PDF. Cambia todo lo que dependía de EE.UU.: fuentes, moneda, unidades, impuestos, crédito y riesgos legales.

## Qué incluye
- `SKILL.md`: orquestador con los comandos y el score.
- `agentes/`: los 5 análisis (comparables, renta, colonia, inversión, mercado).
- `skills/`: rápido, aviso, crédito, comparar, terreno, checklist legal.
- `scripts/calc_mx.py`: cálculos exactos (hipoteca, flujo de renta, gastos de cierre, score). Sin dependencias.
- `scripts/generar_pdf.py`: PDF en español con tablas y gráficas (reportlab).
- `ejemplos/ejemplo.json`: datos de muestra (ficticios) para probar el PDF.

## Uso en un agente IA
Cargar `SKILL.md` y los archivos de `agentes/` y `skills/` como instrucciones/skills del agente. El agente necesita búsqueda web y lectura de páginas. Para correr los scripts necesita Python 3 (el PDF requiere `pip install reportlab`).

## Uso en Claude Code
Copiar la carpeta a `~/.claude/skills/inmobiliario-mx/` y pedir: "/comparador analizar Av. Vallarta 1234, Col. Americana, Guadalajara".

## Aviso
Es investigación de apoyo, no avalúo ni asesoría legal, fiscal o financiera. Los precios de portales son precios de oferta, no de cierre. Los rangos de tasas, impuestos y reglas de Infonavit cambian: el agente debe verificarlos en la fuente el día del análisis (la lista de fuentes está en cada archivo).

## Créditos y licencia
Inspirado en [zubair-trabzada/ai-realestate-claude](https://github.com/zubair-trabzada/ai-realestate-claude) (MIT). Esta versión está escrita de nuevo para México. Licencia MIT, ver `LICENSE`.
