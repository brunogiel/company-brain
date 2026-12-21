# Changelog

## 0.2.0 · 2026-12-21
- Kits opcionales en `kits/`: escribir (redactar, anti-slop, last-check, leccion), reuniones (transcribir,
  minutas, panel) y mejorar la base (evaluar-skill, retro, dreaming, prompts).
- `9. Sistema/datos-sensibles.md`: qué información puede pasar por Claude, área por área.
- `9. Sistema/uso.md` y tablero de uso en la auditoría semanal.
- Escribir en un sistema: prueba en seco, OK y registro de cómo se deshace (crear-skill y conexiones).
- Copia de seguridad y cómo traer una versión nueva sin pisar lo propio.
- Cuando la base es grande: permisos por área, logs por año, índice de conocimiento.
- README: «Cuándo no conviene».
- Registro de corridas en `9. Sistema/corridas/` (`registrar.py`): una línea JSON por corrida con quién,
  qué skill, cuándo, resultado, problemas y archivos tocados. El `mapa` muestra la última corrida de cada skill
  y las corridas con problemas; la auditoría las cuenta.
- Registro de correcciones en `9. Sistema/correcciones/`: qué salió mal, por skill o área, y cuántas veces
  pasó. A la segunda avisa que conviene un chequeo automático; a la tercera, ⚠ reincidente.
- Rutinas: un archivo por rutina, sin lista aparte. La skill `mapa` arma la vista de todas, con estado, dueño
  y última corrida.

## 0.1.0 · 2026-12-21
Primera versión.
- Estructura de la base: Inbox, Áreas (con plantilla de área), Recursos, Archivo y `9. Sistema/`.
- La muralla: la base guarda solo el motor; los archivos de trabajo viven afuera, con `enlaces.md`.
- `working-preferences.md`, `arquitectura.md` y `rutinas.md`.
- Skills: `coach`, `mapa` (con `mapa.py`), `crear-skill`, `cierre`, `auditoria-semanal`, `ordenar`, `verificar` y `whatsapp` (QR).
- Manifiesto de plugin de Claude Code.
- Lección en castellano con diagramas: `docs/leccion/es/index.html`.
