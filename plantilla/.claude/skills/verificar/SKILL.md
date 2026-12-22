---
name: verificar
description: >
  Revisa un entregable antes de que salga: que cumpla lo pedido y que sus datos sean reales
  (montos, fechas, CUIT, nombres, referencias, "ya está cargado/mandado"), contra la fuente y no
  contra la memoria. No reescribe: da un veredicto. Usalo cuando alguien diga "verificá esto",
  "chequeá antes de mandar", "¿estos números están bien?", "revisá que hiciste lo que pedí".
ambito: base
version: 1.0
estado: prueba
prueba: 0/4
---

# verificar · el control antes de mandar

## Qué es
Claude puede afirmar un monto, una fecha o un «ya lo cargué» con aplomo y estar equivocado.
Esta skill agarra un entregable y, antes de darlo por bueno, chequea dos cosas: que cumpla lo que se
pidió y que cada dato coincida con su fuente (la planilla, el sistema, el mail original).

## Qué lee y escribe
- **Lee:** el entregable (un borrador, un resumen, una planilla armada) y las fuentes de cada dato,
  con los links del `enlaces.md` del área (y de `2. Recursos/enlaces.md`).
- **Escribe:** nada. Devuelve el veredicto en la conversación.

## Reglas duras
1. **Verifica, no reescribe.** El arreglo es otro paso.
2. **Lo que no se pudo comprobar es ⚠, nunca ✅.**
3. **El veredicto general es el peor de los datos:** un monto mal vuelve todo ❌.
4. **Un estado se comprueba en el sistema:** si dice «cargado en el sistema» o «mandado», se mira ahí.

## Flujo
1. **[LAT] Cuánto revisar:** completo si va a alguien de afuera o tiene montos, fechas o datos de
   identificación; liviano si es interno y sin datos duros.
2. **[LAT] Qué se pidió:** en una o dos líneas. Si el pedido era vago y eso cambia el veredicto, una pregunta.
3. **[LAT] ¿Cumple?:** ¿está todo?, ¿tiene la forma pedida?, ¿se fue de tema?
4. **[LAT] Datos:** listar cada monto, fecha, nombre, número de documento, referencia y afirmación de
   estado, y compararlo con su fuente. Cada uno vuelve ✅ coincide / ⚠ no pude comprobar / ❌ no coincide.
5. **[DET] Sumas y cruces de muchas filas** se hacen con un script o con la planilla, no de cabeza.
6. **[DET] Veredicto** = el peor de todos.

## Cómo se ve un buen resultado
```
Veredicto: ⚠ revisá esto antes de mandar
Cumple el pedido: sí
| Dato | Veredicto | Fuente |
|---|---|---|
| Total $ 1.250.000 | ✅ | Planilla de pagos, fila 14 |
| Vence el 15/01 | ❌ dice 18/01 | Factura del proveedor |
| «ya está cargado» | ⚠ sin acceso al sistema | sin fuente |
Para arreglar: corregir la fecha a 18/01.
```

## Cuándo NO usar
- Para un mensaje interno corto sin datos.
- Para mejorar una skill: eso se le pide a Claude sobre su `SKILL.md`.

## Señales de que salió bien
- [ ] Cada dato tiene veredicto y fuente.
- [ ] Lo no comprobado quedó ⚠.
- [ ] El veredicto general es el peor de los individuales.

## Período de prueba
Al terminar cada uso real: contrastar con este `SKILL.md`, aplicar lo obvio, preguntar lo simple.

Corridas:
