# ADR-0002: Las skills se descubren desde .claude/skills

Status: rejected
Date: 2026-12-22

Rechazado el 2026-12-22, antes de mergear: se entiende mejor con las skills a la vista en sus carpetas, con la
tabla «frase → skill», y así no depende de que la app de escritorio descubra las skills de cada área.

## Context
Claude Code solo descubre skills en `.claude/skills/`. Fuera de ahí dependían de una tabla a mano que solo
podía cambiar el dueño.

## Decision
Comunes y de la base en `.claude/skills/`; las de un área en `1. Áreas/<área>/.claude/skills/`. Se va la
tabla «frase → skill»; alcanza con la `description`.

## Consequences
- Una base ya instalada tiene que mover sus carpetas.
- `.claude/` es una carpeta oculta en algunos exploradores de archivos.
