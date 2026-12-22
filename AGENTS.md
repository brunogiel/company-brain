# AGENTS.md · para quien modifica este repo

> **Solo para desarrollar Company Brain.** Si estás instalando o usando la base, ignorá este archivo y seguí
> `plantilla/CLAUDE.md`.

Una base de conocimiento compartida que una organización usa con Claude. Markdown y scripts de Python sin
dependencias.

| Carpeta | Qué es |
|---|---|
| `plantilla/` | Lo que se copia a la carpeta compartida de una organización |
| `kits/` | Skills opcionales |
| `docs/` | La lección y sus dibujos |
| `agents/MEMORY.md` | El registro de decisiones, con fecha y motivo |
| `adr/` | Las decisiones de fondo, una por archivo |

## Cómo se trabaja
**Cada uno desarrolla como quiere.** El repo no pide un método, una herramienta ni una propuesta previa. Lo que sí
comparten todos los cambios está en [`CONTRIBUTING.md`](CONTRIBUTING.md): leelo antes de tocar algo.

- **Este repo es público:** nada de datos de una organización real, tampoco en `agents/` ni en `adr/`.
- **Antes de cambiar algo ya decidido,** buscalo en `agents/MEMORY.md` y en `adr/`. Si decidís algo que otro va a
  querer entender, sumá una línea.
- **Decí qué probaste y qué no.**

## Probar el mapa
```bash
python3 "plantilla/9. Sistema/skills/mapa/mapa.py" plantilla
```
En Windows es `py` o `python`. Los `mapa.*` que genera se descartan.
