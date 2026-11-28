---
name: credito
description: Calcula mensualidad y requisitos con Infonavit, Fovissste y crédito bancario para un precio dado, y compara opciones.
---
# Crédito hipotecario México
Entrada: precio, ingreso mensual comprobable (opcional), enganche (default 20%), plazo (default 20 años), si cotiza al Infonavit o Fovissste.
1. Busca el dato del día (no uses memoria): tasas de al menos 3 bancos, CAT, requisitos de Infonavit (monto máximo, puntaje o requisitos vigentes, subcuenta de vivienda, esquemas como Cofinavit, Unamos Créditos, Mejoravit), Fovissste, y topes de aforo (enganche mínimo típico 10-20%).
2. Corre `python3 scripts/calc_mx.py hipoteca --precio P --enganche-pct 20 --tasa T --anios 20`.
3. Revisa la relación mensualidad/ingreso (los bancos suelen aprobar hasta 30-35% del ingreso; verifícalo).
4. Suma gastos de cierre (calc_mx.py costos).
5. Entrega tabla: opción, tasa, enganche, mensualidad, total pagado, requisitos, lo que falta comprobar. Aclara que es simulación y que la aprobación la da la institución.
Nunca pidas ni guardes NSS, CURP, RFC, estados de cuenta ni claves del cliente en el chat. Si hace falta, que el cliente los capture directo en la institución.
