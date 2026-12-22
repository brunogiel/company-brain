---
name: last-check
description: >
  El último chequeo antes de que una pieza salga a un tercero (cliente, proveedor, organismo,
  presentación, reporte, propuesta): forma, frases y datos. Usalo cuando alguien diga "último check",
  "last check", "revisá esto antes de mandarlo", "chequeá antes de mandar", "pasalo por los tres
  controles", "¿está listo para enviar?". No es para un mail corto de dos líneas ni para algo a medio hacer.
version: 1.0
estado: prueba
prueba: 0/4
---

# last-check · tres controles antes de mandar

## Qué es
Una pieza terminada falla de tres maneras: la forma (el lector no la entiende sin quien la escribió),
las frases (suenan a máquina) y los datos (un número que no cierra). Esta skill corre los tres controles
y junta el resultado. No arregla nada sola: marca y propone.

## Qué lee y escribe
- **Lee:** la pieza (archivo, link o texto pegado), la skill `anti-slop` (`2. Recursos/skills/anti-slop/`),
  la skill base `verificar` (`9. Sistema/skills/verificar/`) y `2. Recursos/voz.md` si existe.
  Las fuentes de los datos, con los links del `enlaces.md` del área (y de `2. Recursos/enlaces.md`).
- **Escribe:** nada sobre la pieza. El informe va a la conversación. Si hace falta una versión
  corregida, queda como archivo nuevo al lado, afuera de la base, con su link en `enlaces.md`.

## Regla dura
**Nadie escribe sobre el original, y nada sale sin OK de una persona.** Los cambios se aplican uno por
uno, después del «va» de quien manda la pieza. Un ⚠ de `verificar` no se redondea a ✅.

## Flujo
1. **[LAT] La pieza y el lector:** en una línea, qué es, para quién y qué tiene que hacer esa persona
   al leerla. Si es un mail o mensaje de dos líneas, frená: alcanza con `anti-slop`.
2. **[LAT] Control de forma.** Preguntas, con cita de la pieza en cada respuesta:
   ¿la primera pantalla se entiende sola?, ¿el lector sabe qué se espera de él?, ¿hay algo que
   sobra o está dicho dos veces?, ¿la reenvía sin explicarla? Devolvé un veredicto (sirve / flojo /
   forma equivocada) y los 3 hallazgos más importantes.
3. **[DET] Control de frases:** corré la skill `anti-slop` en modo marcar: lista los cambios con
   la cita, sin reescribir la pieza.
4. **[DET] Control de datos:** corré la skill `verificar`: cada número, fecha, monto, nombre y cita
   contra su fuente. Vuelve ✅ / ⚠ / ❌ por dato. Si hay un ❌, el veredicto general es ❌.
5. **[LAT]** Si podés, lanzá los tres controles en paralelo con subagentes (cada uno recibe la pieza
   completa, porque no ve la conversación). Si un retorno no cita la pieza, se repite una vez.
6. **[LAT] Informe** de una pantalla: un bloque por control, con sus citas, y dos líneas finales
   (qué coincidió entre controles, qué se contradice). Después, una propuesta de 1 a 3 líneas.
7. **[DET] Devolver la pelota:** «¿Qué cambiás y qué dejás igual aunque un control lo haya marcado?»
   Se aplica solo lo que la persona marque, y la pieza se manda a mano.

## Cómo se ve un buen resultado
```
Pieza: propuesta de servicio para un cliente nuevo. Lector: el gerente, que tiene que aprobar el presupuesto.
FORMA: flojo. "La primera página no dice cuánto cuesta" (cita).
FRASES: 2 cambios, 1 señal suelta ("para que mires").
DATOS: 7 chequeados: 5 ✅, 1 ⚠ (no encontré la fuente del plazo), 1 ❌ (el total no suma).
Veredicto general: ❌ hasta corregir el total.
```

## Cuándo NO usar
- Mail o WhatsApp corto: `anti-slop` solo.
- Una pieza a medio hacer: se revisa cuando esté terminada.
- Para decidir entre dos opciones: eso es una conversación, no un control.

## Señales de que salió bien
- [ ] Los tres controles corrieron y cada uno citó la pieza.
- [ ] Cada dato tiene su estado (✅ / ⚠ / ❌) y su fuente.
- [ ] El original quedó intacto.
- [ ] La persona decidió qué cambiar y mandó ella.

## Período de prueba
Casos que faltan probar: propuesta con montos; presentación; pieza con un dato sin fuente (debe quedar ⚠).
Corridas: (una línea por uso real: fecha, qué salió, qué se corrigió)
