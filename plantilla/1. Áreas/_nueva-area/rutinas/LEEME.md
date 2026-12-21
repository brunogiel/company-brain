# rutinas/ del área

**Una rutina, un archivo.** Cada cosa que corre sola en esta área tiene su propio `<nombre>.md` acá.
No hay una lista aparte que mantener: la skill `mapa` lee todos estos archivos y arma la vista de conjunto.

## Cómo se suma una rutina
1. La skill ya corrió a mano varias veces y salió bien.
2. Se crea `rutinas/<nombre>.md` con el formato de abajo, en ⏸.
3. Cuando el responsable del área decide prenderla, se programa como tarea en Claude desde la cuenta de quien
   va a ser su dueño, en la compu que queda prendida, y el estado pasa a ✅.
4. Si se apaga, el archivo queda con ⏸ y no se borra.

Una rutina corre en la cuenta y la compu de quien la programó: si esa compu está apagada, no corre.

## Formato
```
# <nombre de la rutina>
- **Qué hace:** <una línea>
- **Skill que corre:** `<ruta de la skill>`
- **Cuándo:** <días y hora>
- **Lee:** <de dónde> · **Escribe:** <dónde> (si corre sola: solo resúmenes en el STATUS y propuestas en `0. Inbox/`)
- **Si falla:** <a quién avisa y cómo>
- **Dueño · compu:** <nombre> · <compu donde está programada>
- **Suplente:** <nombre que sabe volver a prenderla>
- **Última corrida:** la toma el `mapa` del registro de corridas (`9. Sistema/corridas/`)
- **Estado:** ⏸ armada, sin prender
```

Estados: ✅ prendida · ⏸ armada, sin prender · ❌ falló la última vez.
