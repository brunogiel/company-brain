# MEMORY.md — company-brain facts & decisions

> Durable *facts and decisions* for this repo: operational/infra facts, a
> decision log, and project state. The **rules** live in [`AGENTS.md`](AGENTS.md);
> the **requirements** (what the system does and why) live in `openspec/specs/`.
> Don't duplicate either here — this file is the log, not the law or the spec.
>
> Keep entries dated. Convert relative dates to absolute. Append; don't rewrite
> history.

---

## Project state

- **Status (2026-12-22):** v0.3.1 en `main`. PR #6 (Windows, chequeos de CBU, CUIT y claves, guía de uso) espera
  revisión.
- **Specs:** `openspec/specs/` está vacío; se llena con cada cambio nuevo.

---

## Decision log

Newest first. One entry per decision: date, what was decided, why.

- **2026-12-22 — Las skills quedan en carpetas visibles** (`9. Sistema/skills/`, `2. Recursos/skills/`, cada
  área), con la tabla en `CLAUDE.md`. Reemplaza las dos entradas de abajo sobre `.claude/` (ADR-0002
  rechazado). En `.claude/` de la plantilla queda solo `settings.json`. Propuesto en PR #6.
- **2026-12-22 — Una tarea, una conversación nueva.** Un chat largo se llena; el contexto está en la base.
  Propuesto en PR #6.
- **2026-12-22 — El mapa lee archivos con BOM** (editores de Windows). Propuesto en PR #6.
- **2026-12-22 — La base es la única memoria:** la plantilla apaga la memoria automática de Claude Code y las
  reglas piden buscar antes de preguntar y decir de dónde sale cada dato. Hay una hoja de uso de una página
  (`plantilla/COMO-USAR.md`). Propuesto en PR #6.
- **2026-12-22 — Las decisiones del proyecto se registran acá**, con el template agéntico (OpenSpec,
  ADRs, `agents/`).
- **2026-12-22 — Primero tiene que funcionar y evitar errores; las mejoras, después.**
- **2026-12-22 — El mapa avisa CBU y CUIT escritos en la base** (archivo y línea, nunca el valor). Mira el
  formato, no el dígito verificador: puede marcar de más, pero no deja pasar un número mal tipeado.
  Propuesto en PR #6.
- **2026-12-22 — El chequeo mira CBU, CUIT y claves.** Mails y teléfonos quedan afuera para no llenar el
  mapa de avisos. Propuesto en PR #6.
- **2026-12-22 — Los datos se consultan, no se copian** (ADR-0003). Propuesto en PR #6.
- **2026-12-22 — Skills en `.claude/skills/`** (ADR-0002). Propuesto en PR #6.
- **2026-12-22 — `.claude/` de la raíz la cambia solo el dueño**, como `9. Sistema/`. Las skills de la base
  se distinguen de las comunes con `ambito: base`. Propuesto en PR #6.
- **2026-12-22 — Windows se soporta:** los scripts escriben en UTF-8 y los comandos avisan que es `py` o
  `python`. Propuesto en PR #6.
- **2026-12-22 — La instalación se hace de la forma más simple posible:** directo en el Drive de la
  organización, con su cuenta de Claude, sin armar la carpeta aparte.

---

## Operational / infra facts

- El uso previsto incluye Windows con la carpeta compartida sincronizada en cada compu.
- Sin probar todavía: la app de escritorio en Windows y la sincronización de `.claude/settings.json`.
- `.claude/skills/plan` y `review-plan` son symlinks a `.agents/`; en Windows hace falta
  `core.symlinks=true`.

---

## Maintenance

- After completing a significant task, append the decision or operational fact
  here (dated). Track: stack decisions, env var names, deploy/infra changes,
  gotchas. Don't record requirements (those go in specs) or restate rules
  (those go in `AGENTS.md`).
