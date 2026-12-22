---
name: retro
description: >
  Cierra el período de prueba de una skill nueva. Después de cada uso real compara lo que pasó
  con su SKILL.md, aplica lo obvio con el OK del dueño del área, pregunta lo simple, anota el resto
  y mueve el contador prueba n/N. Usalo cuando alguien diga "retro de esta skill", "cerrá la
  prueba de X", "cómo salió la skill X", "sumá la corrida", o cuando una skill con estado
  prueba termina un uso real.
version: 1.0
estado: prueba
prueba: 0/4
---


> Lee también las correcciones abiertas de la skill: `python3 "9. Sistema/correcciones/registrar.py" --listar <skill>`.

# retro · que cada uso real mejore la skill

## Qué es
Una skill nueva nace a prueba (`estado: prueba`, `prueba: 0/N`). Esta skill se corre al terminar
cada uso real: mira qué pasó, lo compara con lo que la skill dice que hace, arregla lo evidente,
pregunta lo simple y anota lo demás. Al llegar a N/N propone aprobarla.

## Qué lee y escribe
- **Lee:** el `SKILL.md` de la skill a prueba y lo que pasó en el uso (la conversación, el
  resultado, lo que la persona corrigió).
- **Escribe directo:** en la skill probada, solo lo obvio y solo con el OK del dueño del área; su
  contador `prueba: n/N`; y una línea en su sección `## Período de prueba`.
- **Escribe como propuesta:** lo no obvio, en `0. Inbox/` marcado ⏳.
- **Nunca toca:** otras skills, el `CLAUDE.md` raíz, `9. Sistema/`, `2. Recursos/`.

## Regla dura
**Lo que cambia algo que alguien ve o eligió no se aplica sin preguntar.** Si la skill vive en
`.claude/skills/`, cualquier cambio necesita el OK del dueño de la carpeta. Si nadie puede
responder (la corrida fue de una rutina), todo va al Inbox y nada se edita.

## Flujo
1. **[DET]** Leer el `SKILL.md` y su `prueba: n/N`. Si no dice `estado: prueba`, parar: no aplica.
2. **[LAT]** Contrastar: qué pasos se siguieron, cuáles se saltearon o fallaron, qué corrigió la
   persona, qué dice el documento que la corrida contradijo.
3. **[LAT]** Clasificar cada hallazgo:
   - **Obvio:** una sola respuesta correcta y no cambia lo que la persona ve (un nombre de carpeta
     roto, un paso que la corrida probó que no anda, una frase que se contradice). Se aplica, con
     el OK del dueño del área, y se lista.
   - **Simple:** cambia una salida, el alcance, el tono o un umbral, pero se decide con sí o no.
     Se pregunta antes de cerrar.
   - **Complejo:** pide pensarlo o cruzarlo con otras skills. Va al Inbox como propuesta.
4. **[DET]** Anotar en `## Período de prueba` una línea: fecha, qué se aplicó, qué se preguntó.
5. **[DET]** Subir el contador en uno. Un uso de prueba el mismo día en que se creó la skill no cuenta.
6. **[LAT]** Si llegó a `N/N` y las dos últimas corridas no trajeron nada que no fuera obvio,
   preguntar al dueño del área si la aprueba (`estado: aprobado`). Si siguen apareciendo cosas, se
   queda a prueba y se avisa por qué.
7. **[DET]** Si pasaron 30 días y no llegó a 3 usos, la prueba falló: se propone archivarla (su carpeta pasa de
   `.claude/skills/` a `3. Archivo/`). Lo decide el dueño.

## Cómo se ve un buen resultado
```
## Retro de «resumen-de-reunion» · uso 2 de 4
- Aplicado (con OK de la responsable de Ventas): el paso 3 decía «carpeta Actas»; la real es «Reuniones».
- Pregunta: ¿el resumen lleva los nombres de quienes asistieron? (hoy no los trae)
- Al Inbox ⏳: unir esta skill con «mail-de-seguimiento». Pide pensarlo.
- Contador: prueba 2/4
```

## Cuándo NO usar
- La skill ya está aprobada: para mejorarla se usa `evaluar-skill`.
- No hubo un uso real, solo una prueba del mismo día en que se armó.
- Dentro de una rutina sin nadie mirando: ahí solo se anotan propuestas, sin editar.

## Señales de que salió bien
- [ ] Cada hallazgo quedó clasificado como obvio, simple o complejo.
- [ ] Lo aplicado tiene el OK del dueño y quedó listado.
- [ ] El contador subió en uno y la línea de la corrida está escrita.
- [ ] Al llegar a N/N se preguntó por la aprobación y no se aprobó sola.

## Período de prueba
Casos que faltan probar: cierre en N/N con corridas limpias · prueba fallida por falta de uso.

Corridas:
