---
name: auditoria-semanal
description: >
  Revisa la salud de la base y propone arreglos chicos; no toca nada sin OK. Busca archivos de
  trabajo que se colaron adentro, links rotos, skills sin fila, áreas con el STATUS viejo, notas
  vencidas, reglas que se contradicen, Inbox sin cocinar y un CLAUDE.md que engorda. Usalo cuando alguien diga "auditá la base", "revisión
  semanal", "¿está todo ordenado?", "cómo está la base". Buena candidata a rutina (viernes).
version: 1.2
estado: prueba
prueba: 0/4
---

# auditoria-semanal · la revisión de salud

## Qué es
Una pasada liviana sobre nombres, fechas y estados que deja una lista corta de arreglos para que el
dueño elija. Es lo que evita que la base se desordene de a poco.

## Qué lee y escribe
- **Lee:** el árbol de la base (nombres, extensiones, fechas), las tablas del `CLAUDE.md` raíz y de
  cada área, las reglas, skills y notas de `conocimiento/` de cada área, `2. Recursos/enlaces.md` y
  `1. Áreas/*/enlaces.md`, los archivos de `rutinas/` (de cada área y de `9. Sistema/`), `0. Inbox/`.
- **Escribe:** durante la corrida, solo propuestas ⏳ en `0. Inbox/` (contradicciones, huecos). Después del OK, aplica solo lo aprobado, ítem por ítem.

## Regla dura
**Propone, no toca.** Nunca mueve, borra ni renombra nada sin el OK explícito de cada ítem.
**Claude no decide si una regla sigue valiendo:** lo decide una persona (el responsable del área).

## Chequeos
1. **[DET] La muralla:** archivos que no deberían estar adentro (`.xlsx`, `.csv`, `.pdf`, imágenes,
   exports, Google Sheets o Docs). Cada uno se propone mover a su carpeta de trabajo + link en `enlaces.md`.
   Y los CBU, CUIT o claves que marque la skill `mapa`: van primero en el reporte, y se propone borrarlos.
2. **[DET] Links:** cada fila de `enlaces.md` tiene link; los que se pueden abrir, abren. Se revisa
   `2. Recursos/enlaces.md` (el común) y el `enlaces.md` de cada área (`1. Áreas/*/enlaces.md`);
   cada fila rota se le propone a su responsable.
3. **[DET] Skills:** cada carpeta de `skills/` tiene fila en el `CLAUDE.md` raíz, y cada fila apunta a
   una carpeta que existe. Skills a prueba con más de 30 días y menos de 3 usos.
4. **[DET] Áreas:** `STATUS.md` sin tocar hace más de 14 días; áreas con `<...>` sin completar.
5. **[DET] Rutinas:** cada archivo de rutina tiene dueño, suplente y estado; las marcadas ❌; las que no
   corrieron cuando debían (sin línea reciente en `9. Sistema/corridas/`); las de un dueño que ya no está en la tabla de personas.
6. **[DET] Inbox:** ítems con más de 14 días.
7. **[DET] Copias en conflicto:** archivos `(1).md` o con «conflict» en el nombre que deja el Drive cuando
   dos personas editan a la vez. Se propone cuál queda.
8. **[DET] Cambios de la semana:** qué reglas, skills y archivos de `9. Sistema/` cambiaron y quién los pidió.
   Va primero en el reporte, para el dueño.
9. **[DET] Correcciones:** `registrar.py --listar-todo` de `9. Sistema/correcciones/`. Las ⚠ reincidentes van
   primero en el reporte, con su propuesta, para que el responsable decida aplicarla.
10. **[DET] Inbox pendiente del dueño:** propuestas de cambio a `9. Sistema/`, raíz o Recursos que esperan su OK.
11. **[DET] Tablero de uso:** desde `9. Sistema/corridas/`: cuántas corridas hubo esta semana, de qué skills y
    quién; cuáles salieron con problemas o fallaron (van arriba del reporte); cuántas correcciones se anotaron
    en los logs; qué skills no se usaron, y qué STATUS tiene más de
    14 días. Se suma una fila a `9. Sistema/uso.md` (fecha y los cuatro números) para ver la tendencia.
12. **[DET] Peso del `CLAUDE.md` raíz** en caracteres: hasta 30.000 sano; más, proponer mover secciones
   al `CLAUDE.md` del área (mover, nunca borrar).
13. **[DET] Notas vencidas y sin fuente:** en cada `conocimiento/`, las notas con `validado` + `revisar cada`
    ya pasado, y las que no tienen `fuente:`. Cada una se lista con el responsable de su área, que decide si
    la regla sigue valiendo o si se actualiza.
14. **[LAT] Contradicciones y huecos:** leer las reglas de cada área (`CLAUDE.md`), sus skills y sus notas.
    Marcar (a) reglas que dicen lo contrario («a 30 días» en un lugar, «a 15» en otro) y (b) preguntas que
    alguien hizo y la base no pudo contestar (se sacan de `correcciones/` y de `0. Inbox/`). Cada hallazgo va
    al `0. Inbox/` como propuesta ⏳, con su origen (archivos y líneas), para que decida el responsable.
    Las líneas «pregunta sin respuesta» que deja el coach se juntan aparte: cuántas veces apareció cada una y una
    respuesta propuesta para `9. Sistema/faq.md`. La suma solo el dueño, con su OK.
15. **[DET] Skills que copian una regla:** una skill que repite el texto de una regla de `conocimiento/` en
    vez de linkear su nota. Se propone reemplazar la copia por el link (y subir la versión de la skill).
16. **[LAT]** Armar el reporte con el formato de abajo: 3 a 5 arreglos concretos, de a uno.

## Cómo se ve un buen resultado
```
## ✅ Sano
- Las 8 skills tienen fila y carpeta.

## ⚠️ Para arreglar
- 🔴 «resumen-noviembre.xlsx» está en 1. Áreas/Administración/: moverlo a la carpeta de trabajo y anotar el link.
- 🟡 STATUS de Ventas sin tocar hace 20 días.

## ❓ Dudas
- ¿«cheques.md» es regla (queda) o registro diario (va afuera)?
- Contradicción: Administración dice «pagar a 30 días», Atención dice «a 15». Va al Inbox ⏳; decide cada responsable.

---
¿Aplico estos cambios? Decime cuáles sí y cuáles no.
```

## Cuándo NO usar
- Para crear cosas nuevas: eso es `coach` o `crear-skill`.
- Como excusa para reordenar todo de una vez. Para limpiar una carpeta puntual: `ordenar`.

## Señales de que salió bien
- [ ] El reporte tiene la sección «✅ Sano».
- [ ] Las notas vencidas y las contradicciones salieron con su responsable y su origen, y ninguna se resolvió sola.
- [ ] Cada arreglo es concreto (un archivo, una fila) y tiene semáforo.
- [ ] Cerró con la pregunta de aprobación y no tocó nada sin OK.

## Período de prueba
Al terminar cada uso real: contrastar con este `SKILL.md`, aplicar lo obvio, preguntar lo simple.

Corridas:
