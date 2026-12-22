---
name: cierre
description: >
  Al cerrar una conversación o el día, guarda lo durable en su lugar: decisiones al log del área,
  estado al STATUS, cómo se hace algo a conocimiento/, lo suelto al Inbox, y deja el mapa al día.
  Usalo cuando alguien diga "chau", "cierre", "cerrá el día", "documentá", "guardá lo que hicimos", "no perdamos
  esto", "dejalo asentado". Buena candidata a rutina (lun a vie al final del día).
ambito: base
version: 1.2
estado: prueba
prueba: 0/4
---

# cierre · que nada importante quede solo en el chat

## Qué es
Una pasada de cierre que **rutea**: cada cosa que se decidió, cambió o aprendió va a UN lugar
de la base, para que la próxima conversación la encuentre sola.

## Qué lee y escribe
- **Lee:** la conversación entera (si corre a mano) o los archivos cambiados hoy (si corre como rutina),
  y el `CLAUDE.md` + `STATUS.md` de cada área tocada.
- **Escribe directo:** `log-decisiones.md`, `STATUS.md` y `conocimiento/` del área, `0. Inbox/INBOX.md`.
- **Con OK del dueño:** `9. Sistema/working-preferences.md`. **Con OK de quien corresponda:** cualquier cosa fuera de la base.

## Reglas duras
- **Antes de escribir un archivo, lo relee**; después de escribir, lo relee otra vez. Si otra persona lo
  cambió en el medio, suma su entrada sin pisar la otra. Los logs solo se agregan, nunca se reescriben.
- **Nunca copia un archivo de trabajo a la base.** Si apareció una planilla o carpeta nueva, anota su
link en el `enlaces.md` del área (en `2. Recursos/enlaces.md` si la usan todas) y listo.
- **Tampoco copia datos de la fuente** (saldos, montos, CBU, CUIT): anota dónde consultarlos, no el valor.
- **Una regla vive en una sola nota.** Si la regla ya existe en una nota de `conocimiento/`, se actualiza esa
nota (y su `validado`); no se escribe en otro lado.

## A dónde va cada cosa
| Qué pasó | Dónde va |
|---|---|
| Se decidió algo, con su porqué | `log-decisiones.md` del área (arriba), con quién lo pidió |
| Cambió el estado de algo (se destrabó, se trabó, quedó pendiente) | `STATUS.md` del área |
| Se aprendió cómo se hace algo, un caso raro, un error que no se repite | `conocimiento/<tema>.md` del área. Nota nueva: lleva `fuente:` (reunión, persona, documento con link) y `validado:` (la fecha de hoy). Nota existente: se actualiza y cambia su `validado` |
| Una minuta de reunión (solo si el área las guarda) | `1. Áreas/<área>/reuniones/`. Lo decidido va al log; la minuta queda como fuente |
| Una corrección de cómo trabaja Claude con todos | `9. Sistema/working-preferences.md` (con OK del dueño) |
| Algo que parece regla pero salió de un mail, un PDF o una página | `0. Inbox/` con su origen, marcado ⏳ |
| Algo personal de alguien del equipo o de un tercero (sueldo, salud, DNI, CUIT, cuenta bancaria, mail, teléfono) | ningún lado: no se escribe; si hace falta la regla, va con un ejemplo inventado |
| Una idea o una duda para después | `0. Inbox/INBOX.md` |
| Una planilla o carpeta de trabajo nueva | su link en el `enlaces.md` del área (o en `2. Recursos/enlaces.md` si es común) |
| Una skill que corrió | una línea en su `## Período de prueba` si está a prueba |

## Si corre como rutina (sin nadie mirando)
Solo escribe el resumen del día en los `STATUS.md` y lo demás como propuestas en `0. Inbox/`, marcadas ⏳.
No toca `log-decisiones.md`, `conocimiento/`, skills ni `9. Sistema/`: eso lo confirma una persona al día siguiente.

## Flujo
1. **[DET]** Ubicar las áreas tocadas (por la carpeta y por lo que se habló).
2. **[LAT]** Barrer TODO (no solo lo último) y clasificar con la tabla de arriba.
3. **[DET]** Antes de escribir cada cosa, buscar si ya está: si está, se actualiza esa entrada (y el `validado` de su nota).
   Una nota nueva de `conocimiento/` nunca se escribe sin `fuente:` y `validado:`.
4. **[DET] Filtro antes de escribir:** buscar números de documento, CUIT, CBU o cuentas, mails, teléfonos y
   claves en lo que se va a escribir. Si aparecen, se sacan o se reemplazan por un ejemplo inventado.
5. **[DET]** Escribir. Se anota el **estado** («la carga no se hizo porque faltaba la factura»), nunca
   una orden suelta («cargá la factura»): una orden vieja anotada como pendiente se ejecuta sola un mes después.
6. **[DET]** Correr la skill `mapa` para que el mapa quede al día. Si contesta «mapa sin actualizar» porque
   `9. Sistema/` es de solo lectura para esta persona, el cierre salió bien igual: se dice en una línea y sigue.
7. **[DET]** Cerrar con el árbol de lo tocado: solo las carpetas con cambios, y al lado qué quedó.
   Marcas: 🆕 creado · ✏️ editado · ⏳ propuesto, espera OK.

## Cómo se ve un buen resultado
```
<Organización> Brain/
├── 1. Áreas/Administración/
│   ├── ✏️ STATUS.md            «al 15-ene: la rutina de saldos anda a mano; falta prenderla»
│   ├── ✏️ log-decisiones.md    «15-ene: los pagos llevan CUIT (lo pidió el dueño)»
│   └── conocimiento/🆕 cuentas-contables.md
├── 1. Áreas/Administración/✏️ enlaces.md   «+ planilla de cheques»
└── ⏳ 9. Sistema/working-preferences.md  «confirmar siempre el monto antes de armar un borrador»
```

## Cuándo NO usar
- En medio de una tarea: se corre al final.
- Para escribir un resumen para alguien: eso es un entregable, no la base.

## Señales de que salió bien
- [ ] Cada cosa quedó en un solo lugar, sin duplicar.
- [ ] Ningún archivo de trabajo entró a la base.
- [ ] El mapa quedó regenerado, o se dijo que lo actualiza el dueño.
- [ ] Lo que necesita OK quedó marcado ⏳ y no escrito.

## Período de prueba
Al terminar cada uso real: contrastar con este `SKILL.md`, aplicar lo obvio, preguntar lo simple.

Corridas:
