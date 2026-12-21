# rutinas.md · todo lo que corre solo

> La lista única de lo que se ejecuta sin que nadie lo pida. Sirve para que cualquiera (o un
> Claude que entra a hacer mantenimiento) vea de un vistazo qué está prendido.
> Una rutina nace como skill. Cuando ya anda bien a mano, se programa como tarea en Claude y se
> anota acá. Si se apaga, se marca ⏸ y no se borra la fila.

## Cómo se suma una rutina
1. La skill ya corrió a mano varias veces y salió bien.
2. Se escribe su ficha en `1. Áreas/<área>/rutinas/<nombre>.md` (qué hace, horario, qué lee, qué
   escribe, a quién avisa si falla). Las de la base van en `9. Sistema/rutinas/`.
3. Se programa en Claude (tarea programada) desde la cuenta de la organización, en la compu que queda prendida.
   Una rutina corre en la cuenta y la compu de quien la programó: si esa compu se apaga, no corre.
4. Se suma la fila acá, con su dueño y un suplente que sepa volver a prenderla.
5. Toda rutina arranca ⏸ y se prende cuando el responsable del área lo decide.

## Del trabajo (áreas)

| Rutina | Área | Cuándo | Qué hace | Ficha | Dueño · compu | Suplente | Última corrida | Estado |
|---|---|---|---|---|---|---|---|---|
| *(ejemplo)* saldos de proveedores | `<Administración>` | lun a vie 9:00 | lee el sistema y escribe la planilla de saldos | `1. Áreas/<Administración>/rutinas/saldos.md` | `<nombre> · <compu>` | `<nombre>` | `<fecha>` | ⏸ armada, sin prender |

## De la base (mantenimiento)

| Rutina | Cuándo | Qué hace | Skill | Estado |
|---|---|---|---|---|
| cierre | lun a vie 19:00 | deja STATUS, logs y mapa al día | `9. Sistema/skills/cierre/` | ⏸ |
| auditoría semanal | viernes 18:00 | busca desorden, links rotos y archivos fuera de lugar; propone, no toca | `9. Sistema/skills/auditoria-semanal/` | ⏸ |
| mapa | después del cierre | regenera `mapa.md` y su página | `9. Sistema/skills/mapa/` | ⏸ |

Estados: ✅ prendida · ⏸ armada, sin prender · ❌ falló la última vez (ver su ficha).
