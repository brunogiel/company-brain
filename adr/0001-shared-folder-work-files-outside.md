# ADR-0001: La base es una carpeta compartida sin archivos de trabajo

Status: accepted
Date: 2026-12-22

## Context
La tiene que usar gente no técnica, sin servidores ni repositorios que mantener. Registra un diseño que
ya estaba en la versión 0.3.1.

## Decision
La base es una carpeta de texto plano en el Drive de la organización. Guarda reglas, estado, decisiones,
skills y rutinas. Los archivos de trabajo quedan afuera y se enlazan.

## Consequences
- Los permisos son los que dé el Drive.
- Dos ediciones a la vez pueden dejar copias en conflicto.
