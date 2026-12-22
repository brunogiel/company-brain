# Contribuir

## Lo que no entra nunca
Este repo es público. **Nada de datos de una empresa real:** nombres de clientes, de personas, montos,
links a planillas, números de cuenta, claves, capturas. Todo ejemplo va con `<...>` o inventado y
genérico. Lo que es de una instalación (la base de una empresa) vive en el Drive de esa empresa y no
vuelve al repo.

## Antes de hacer un fork
Si vas a usar la base en tu organización, no la completes dentro del fork: copiá `plantilla/` a tu carpeta
compartida. Un fork público con la plantilla completa publica tus datos.

## Cómo se cambia
1. Un branch por cambio y un pull request. Nada va directo a `main`.
2. Si el cambio toca una skill, sube su versión en el `CHANGELOG.md`.
3. Si cambia la estructura de carpetas, se actualizan juntos: `README.md`, `plantilla/CLAUDE.md`,
   `plantilla/9. Sistema/arquitectura.md` y el `coach`.
4. Corré `python3 "plantilla/9. Sistema/skills/mapa/mapa.py" plantilla` y descartá los `mapa.*`
   generados antes de commitear (están en `.gitignore`).
5. La lección se edita en `docs/leccion/es/index.html` y se copia a la plantilla:
   `cp docs/leccion/es/index.html "plantilla/9. Sistema/leccion.html"`.
6. Si decidís algo que otro va a querer entender, sumá una línea en `agents/MEMORY.md`; si es de fondo, un archivo en
   `adr/`. Cómo llegás al cambio lo elegís vos: el repo no pide un método ni una herramienta.

## Estilo
Castellano, claro, sin tecnicismos que no hagan falta. Una idea por oración. Cada skill sigue la
plantilla de `crear-skill`.
