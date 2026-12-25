# ADR-0003: Los datos se consultan en su fuente, no se copian

Status: proposed
Date: 2026-12-22

## Context
Saldos, montos, CBU y CUIT viven en planillas y sistemas. Una copia en una nota queda vieja, se sincroniza
a todas las compus y puede terminar en un pago mal hecho.

## Decision
Claude los lee de la fuente cuando una tarea los necesita y no los guarda en la base. El mapa avisa los CBU
y CUIT que igual hayan quedado escritos.

## Consequences
- Cada tarea vuelve a leer la fuente.
- La regla depende de que Claude la cumpla; el chequeo avisa después y puede marcar de más.
