# Decisiones de fondo (ADR)

Una por archivo: las que condicionan cambios futuros y conviene poder leer enteras. Las demás van como una línea en
[`agents/MEMORY.md`](../agents/MEMORY.md).

- **Nombre:** `NNNN-titulo-corto.md`, con el número que sigue al más alto. No se reusan números.
- **Contenido:** título, `Status` (proposed, accepted o rejected), `Date`, y tres partes cortas: Context, Decision y
  Consequences.
- **Una aceptada no se edita.** Si cambia, se escribe otra que dice `Supersedes: ADR-NNNN` y la vieja queda como
  historia.
- **Las rechazadas también se guardan:** evitan probar de nuevo lo que ya se descartó.
