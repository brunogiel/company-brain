# ADR-0002: Las skills se descubren desde .claude/skills

Status: proposed
Date: 2026-12-22

## Context
Claude Code solo descubre skills en `.claude/skills/`. Fuera de ahí dependían de una tabla a mano que solo
podía cambiar el dueño.

## Decision
Comunes y de la base en `.claude/skills/`; las de un área en `1. Áreas/<área>/.claude/skills/`. Se va la
tabla «frase → skill»; alcanza con la `description`.

## Consequences
- Una base ya instalada tiene que mover sus carpetas.
- `.claude/` es una carpeta oculta en algunos exploradores de archivos.
