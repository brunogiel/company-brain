---
name: auditoria-semanal
description: >
  Revisa la salud de la base y propone arreglos chicos; no toca nada sin OK. Busca archivos de
  trabajo que se colaron adentro, links rotos, skills sin fila, áreas con el STATUS viejo, Inbox
  sin cocinar y un CLAUDE.md que engorda. Usalo cuando alguien diga "auditá la base", "revisión
  semanal", "¿está todo ordenado?", "cómo está la base". Buena candidata a rutina (viernes).
estado: prueba
prueba: 0/4
---

# auditoria-semanal · la revisión de salud

## Qué es
Una pasada liviana sobre nombres, fechas y estados que deja una lista corta de arreglos para que el
dueño elija. Es lo que evita que la base se desordene de a poco.

## Qué lee y escribe
- **Lee:** el árbol de la base (nombres, extensiones, fechas), las tablas del `CLAUDE.md` raíz y de
  cada área, `2. Recursos/enlaces.md`, los archivos de `rutinas/` (de cada área y de `9. Sistema/`), `0. Inbox/`.
- **Escribe:** nada durante la corrida. Después del OK, aplica solo lo aprobado, ítem por ítem.

## Regla dura
**Propone, no toca.** Nunca mueve, borra ni renombra nada sin el OK explícito de cada ítem.

## Chequeos
1. **[DET] La muralla:** archivos que no deberían estar adentro (`.xlsx`, `.csv`, `.pdf`, imágenes,
   exports, Google Sheets o Docs). Cada uno se propone mover a su carpeta de trabajo + link en `enlaces.md`.
2. **[DET] Links:** cada fila de `enlaces.md` tiene link; los que se pueden abrir, abren.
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
13. **[LAT]** Armar el reporte con el formato de abajo: 3 a 5 arreglos concretos, de a uno.

## Cómo se ve un buen resultado
```
## ✅ Sano
- Las 8 skills tienen fila y carpeta.

## ⚠️ Para arreglar
- 🔴 «resumen-noviembre.xlsx» está en 1. Áreas/Administración/: moverlo a la carpeta de trabajo y anotar el link.
- 🟡 STATUS de Ventas sin tocar hace 20 días.

## ❓ Dudas
- ¿«cheques.md» es regla (queda) o registro diario (va afuera)?

---
¿Aplico estos cambios? Decime cuáles sí y cuáles no.
```

## Cuándo NO usar
- Para crear cosas nuevas: eso es `coach` o `crear-skill`.
- Como excusa para reordenar todo de una vez. Para limpiar una carpeta puntual: `ordenar`.

## Señales de que salió bien
- [ ] El reporte tiene la sección «✅ Sano».
- [ ] Cada arreglo es concreto (un archivo, una fila) y tiene semáforo.
- [ ] Cerró con la pregunta de aprobación y no tocó nada sin OK.

## Período de prueba
Al terminar cada uso real: contrastar con este `SKILL.md`, aplicar lo obvio, preguntar lo simple.

Corridas:
