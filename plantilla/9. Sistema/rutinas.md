# rutinas.md · todo lo que corre solo

> La lista única de lo que se ejecuta sin que nadie lo pida. Sirve para que cualquiera (o un
> Claude que entra a hacer mantenimiento) vea de un vistazo qué está prendido.
> Una rutina nace como skill. Cuando ya anda bien a mano, se programa como tarea en Claude y se
> anota acá. Si se apaga, se marca ⏸ y no se borra la fila.

## Cómo se suma una rutina
1. La skill ya corrió a mano varias veces y salió bien.
2. Se escribe su ficha en `1. Áreas/<área>/rutinas/<nombre>.md` (qué hace, horario, qué lee, qué
   escribe, a quién avisa si falla). Las de la base van en `9. Sistema/rutinas/`.
3. Se programa en Claude (tarea programada) desde la cuenta de la empresa, en la compu que queda prendida.
4. Se suma la fila acá.

## Del trabajo (áreas)

| Rutina | Área | Cuándo | Qué hace | Ficha | Prendida por | Estado |
|---|---|---|---|---|---|---|
| *(ejemplo)* saldos de proveedores | `<Administración>` | lun a vie 9:00 | lee el sistema y escribe la planilla de saldos | `1. Áreas/<Administración>/rutinas/saldos.md` | `<nombre>` | ⏸ armada, sin prender |

## De la base (mantenimiento)

| Rutina | Cuándo | Qué hace | Skill | Estado |
|---|---|---|---|---|
| cierre del día | lun a vie 19:00 | deja STATUS, logs y mapa al día | `9. Sistema/skills/cierre-del-dia/` | ⏸ |
| auditoría semanal | viernes 18:00 | busca desorden, links rotos y archivos fuera de lugar; propone, no toca | `9. Sistema/skills/auditoria-semanal/` | ⏸ |
| mapa | después del cierre del día | regenera `mapa.md` y su página | `9. Sistema/skills/mapa/` | ⏸ |

Estados: ✅ prendida · ⏸ armada, sin prender · ❌ falló la última vez (ver su ficha).
