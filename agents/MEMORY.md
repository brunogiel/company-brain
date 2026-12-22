# Registro de decisiones · company-brain

> Qué se decidió en este repo, cuándo y por qué. Las nuevas van arriba, con fecha. Una decisión que cambia no se
> borra: se suma la nueva y se marca la vieja como reemplazada. Las de fondo tienen su archivo en
> [`adr/`](../adr/README.md). Las reglas para contribuir están en [`CONTRIBUTING.md`](../CONTRIBUTING.md).

## Decisiones

- **2026-12-22 · Cada uno desarrolla como quiere.** El repo guarda decisiones, no un método: no pide propuesta
  previa ni una herramienta. Se descartó sumar OpenSpec y el modo coordinado, porque eso lo elige cada persona.
- **2026-12-22 · Un solo `AGENTS.md` en la raíz, sin `CLAUDE.md`.** Lo leen Codex, Cursor y Claude Code (desde la
  2.1.277), así no hay una copia por programa. Un `CLAUDE.md` en la raíz lo leería también quien usa `plantilla/` adentro del clon.
- **2026-12-22 · Las decisiones del proyecto se registran acá y en `adr/`.**
- **2026-12-22 · El chequeo de CBU y claves prefiere marcar de más.** Reconoce un CBU en grupos y una clave sin
  números; una persona descarta lo que no es. PR 8, versión 0.4.1.
- **2026-12-22 · Las skills quedan en carpetas visibles** (`9. Sistema/skills/`, `2. Recursos/skills/`, cada área),
  con la tabla en `CLAUDE.md`. En `.claude/` de la plantilla queda solo `settings.json`. PR 6, ADR-0002 rechazado.
- **2026-12-22 · Una tarea, una conversación nueva.** Un chat largo se llena; el contexto está en la base. PR 6.
- **2026-12-22 · El mapa lee archivos con BOM** (editores de Windows). PR 6.
- **2026-12-22 · La base es la única memoria:** la plantilla apaga la memoria automática de Claude Code y las reglas
  piden buscar antes de preguntar y decir de dónde sale cada dato. Hay una hoja de uso (`plantilla/COMO-USAR.md`).
  PR 6.
- **2026-12-22 · Primero tiene que funcionar y evitar errores; las mejoras, después.**
- **2026-12-22 · El mapa avisa CBU y CUIT escritos en la base** (archivo y línea, nunca el valor). Mira el formato,
  no el dígito verificador: puede marcar de más, pero no deja pasar un número mal tipeado. PR 6.
- **2026-12-22 · El chequeo mira CBU, CUIT y claves.** Mails y teléfonos quedan afuera para no llenar el mapa de
  avisos. PR 6.
- **2026-12-22 · Los datos se consultan, no se copian.** PR 6, ADR-0003.
- **2026-12-22 · Skills en `.claude/skills/`.** Reemplazada el mismo día: quedan en carpetas visibles (ADR-0002).
- **2026-12-22 · `.claude/` de la raíz de la base la cambia solo el dueño,** como `9. Sistema/`. Reemplazada el
  mismo día, junto con la anterior.
- **2026-12-22 · Windows se soporta:** los scripts escriben en UTF-8 y los comandos avisan que es `py` o `python`.
  PR 6.
- **2026-12-22 · La instalación se hace de la forma más simple posible:** directo en el Drive de la organización,
  con su cuenta de Claude, sin armar la carpeta aparte.

## Para tener en cuenta

- El uso previsto incluye Windows con la carpeta compartida sincronizada en cada compu.
- Sin probar al 2026-12-22: la app de escritorio en Windows, la sincronización de `.claude/settings.json` y que se
  respete el apagado de la memoria.
