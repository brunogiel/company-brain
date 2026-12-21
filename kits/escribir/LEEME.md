# Kit escribir

Para equipos que mandan textos a clientes, proveedores o al público y quieren que todos suenen igual,
sin tics de máquina y sin datos flojos. Son cuatro skills que se usan solas o en cadena:
`redactar` escribe, `anti-slop` limpia, `last-check` controla antes de mandar y `leccion` explica un tema al equipo.

| Skill | Para qué | Frases de ejemplo |
|---|---|---|
| `redactar` | Escribe con la voz de la organización. La primera vez arma `2. Recursos/voz.md`, que aprueba el dueño. | «redactá», «contestá este mail», «armame un texto» |
| `anti-slop` | Saca el olor a IA en una pasada. Trae `reglas.md` con las reglas completas. | «pasalo por anti-slop», «esto suena a IA» |
| `last-check` | Último control antes de mandar a un tercero: forma, frases (usa `anti-slop`) y datos (usa `verificar`). | «último check», «revisá antes de mandar» |
| `leccion` | Explica un tema en un solo HTML autocontenido, a fondo o nivel cero. | «hacé una lección sobre esto», «explicalo con dibujos» |

Todas nacen a prueba (`estado: prueba`) y se aprueban después de usarse de verdad. Ninguna manda nada
sola: lo que sale a un tercero lo manda una persona.

## Cómo instalar
Con el OK del dueño de la base:
1. Copiá la carpeta de cada skill a `2. Recursos/skills/` (por ejemplo `2. Recursos/skills/redactar/`).
   `anti-slop` va con su `reglas.md` adentro.
2. Sumá su fila (frase → skill) a la tabla **Skills** del `CLAUDE.md` raíz. Por ejemplo:
   `«redactá», «contestá este mail» | 2. Recursos/skills/redactar/`.
3. Instalá primero `anti-slop`: `redactar` y `last-check` lo usan. `last-check` también usa la skill
   base `verificar`, que ya viene en `9. Sistema/skills/`.
4. Probá cada una con un caso real y anotá la corrida en su «Período de prueba».

`2. Recursos/` y el `CLAUDE.md` raíz solo los cambia el dueño. Si lo pide otra persona, queda como
propuesta en `0. Inbox/`.
