<!--
  Archivo raíz del Company Brain. Es lo primero que lee Claude en cada conversación.
  Es un mapa, no un manual: dice qué existe y dónde. El cómo funciona vive en el CLAUDE.md
  de cada área y en el SKILL.md de cada skill. Mantenelo corto.
  Los <...> se completan al instalar (lo guía el coach).
-->

# CLAUDE.md · `<Empresa>` Brain

> Esta carpeta es el motor de cómo trabaja `<Empresa>` con Claude: reglas, estado, decisiones,
> skills y rutinas. **No guarda archivos de trabajo**: esos viven en el Drive de la empresa y
> acá solo se apunta a ellos.
> ¿No sabés por dónde seguir? Escribí **«coach»**.

## Reglas de arranque (siempre)

1. Leé este archivo y `9. Sistema/working-preferences.md` (cómo quiere trabajar el equipo).
2. Si el pedido es de un área, leé `1. Áreas/<área>/CLAUDE.md` y su `STATUS.md`. No escanees todo el árbol.
3. Si el pedido matchea una fila de **Skills** (abajo), seguí ese `SKILL.md`.
4. **La muralla.** Nunca guardes acá un archivo de trabajo (planilla, factura, presupuesto, PDF, export).
   Se lee y se escribe donde vive, y su link queda en `2. Recursos/enlaces.md`. Si no sabés dónde va algo,
   mirá `9. Sistema/arquitectura.md`; si sigue sin estar claro, preguntá.
5. **`9. Sistema/` no se edita a mano.** Lo cambia Claude, cuando lo pide alguien con permiso de edición,
   y lo anota en el log del área que corresponda.
6. Lo que una conversación aprende y vale para la próxima se escribe en su archivo (el log o el
   `conocimiento/` del área), no queda en la memoria del chat. Al cerrar el día corre `cierre-del-dia`.
7. Cosas sueltas para después: `0. Inbox/` (ver su `INBOX.md`).
8. Nada sale hacia afuera (mail, mensaje, pago, carga en un sistema) sin el OK explícito de una persona.

## La empresa

- **Qué hace `<Empresa>`:** `<una línea>`
- **Quién es quién:** `<nombre · rol · qué decide>` (una línea por persona)
- **Dueño de esta carpeta:** `<nombre>`. Decide quién la ve y quién la edita.

## Mapa

| Carpeta | Qué guarda |
|---|---|
| `0. Inbox/` | Ideas y pendientes sin decidir. |
| `1. Áreas/<área>/` | Cada área: `CLAUDE.md` (cómo trabaja), `STATUS.md` (hoy), `log-decisiones.md`, `conocimiento/`, `skills/`, `rutinas/`. |
| `2. Recursos/` | Lo que sirve a todas las áreas: `enlaces.md` (dónde está cada archivo de trabajo), `glosario.md`, `skills/` comunes. |
| `3. Archivo/` | Lo que ya no se usa: chats viejos exportados, skills retiradas, plugins migrados. |
| `9. Sistema/` | Lo que hace andar la base. No se toca a mano. Ver su `LEEME.md`. |

Áreas activas:

| Área | Responsable | Entrada |
|---|---|---|
| `<Administración>` | `<nombre>` | `1. Áreas/<Administración>/CLAUDE.md` |

## Skills (frase → skill)

Una skill sin fila acá no se dispara. La fila la agrega `crear-skill`.

| Si alguien dice… | Skill |
|---|---|
| «coach», «cómo uso esto», «dónde va esto», «qué hago ahora» | `9. Sistema/skills/coach/` |
| «mapa», «mostrame la base», «qué skills hay» | `9. Sistema/skills/mapa/` |
| «armemos una skill», «esto lo hago siempre» | `9. Sistema/skills/crear-skill/` |
| «cerrá el día», «documentá», «guardá lo que hicimos» | `9. Sistema/skills/cierre-del-dia/` |
| «auditá la base», «revisión semanal», «¿está todo ordenado?» | `9. Sistema/skills/auditoria-semanal/` |
| «ordená esta carpeta», «limpiá X», «qué sobra acá» | `9. Sistema/skills/ordenar/` |
| «verificá esto», «chequeá antes de mandar» | `9. Sistema/skills/verificar/` |
| «conectá WhatsApp», «mandá por WhatsApp» | `2. Recursos/skills/whatsapp/` |
| `<frase real del equipo>` | `1. Áreas/<área>/skills/<skill>/` |

## Rutinas

Todo lo que corre solo está listado en `9. Sistema/rutinas.md`, con horario y quién la prendió.
Una rutina nace como skill; ya pulida, se programa como tarea en Claude y se anota ahí.

---
> Base: [company-brain](https://github.com/brunogiel/company-brain) (MIT). El mapa completo, con fechas: `9. Sistema/mapa.md`.
