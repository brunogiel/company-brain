# Changelog

## 0.3.0 · 2026-12-21
- **Notas con fuente y fecha:** cada nota de `conocimiento/` dice de dónde salió (`fuente:`, obligatoria) y
  cuándo se validó (`validado:`, la pone Claude al crearla). `revisar cada:` es opcional. La auditoría lista
  las notas vencidas y las que no tienen fuente; el mapa las muestra.
- **Cada regla se escribe una sola vez:** vive en su nota de `conocimiento/` y las skills la linkean.
- **Versión en cada skill** (`version:` en el `SKILL.md`) y **preguntas de prueba** opcionales, con su
  respuesta esperada. `evaluar-skill` las corre.
- **Registro de corridas:** suma con qué versión corrió la skill (`--version`) y qué archivos leyó (`--leyo`).
  Nunca anota archivos de `solo-dueño/` ni sensibles.
- **Enlaces por área:** cada área tiene su `enlaces.md`; `2. Recursos/enlaces.md` queda para lo común. El
  coach arma los enlaces con un barrido inicial (solo nombres y links) y el mapa suma una vista de enlaces.
- **Permisos:** `9. Sistema/permisos.md` con el diseño por plan del Drive y cuatro tipos de usuario.
  `corridas/` y `correcciones/` las escriben todos. Cada área puede escribir «Quién tiene acceso» y
  «Objetivos del área». El coach le dice a cada persona qué acceso tiene.
- **Vista de personas solo para el dueño:** `9. Sistema/solo-dueño/`, que arma `mapa.py --personas`.
- **Auditoría:** contradicciones entre reglas, skills y notas, y preguntas que la base no pudo contestar.
- **Minutas por área** en `reuniones/` (kit de reuniones) y **dreaming por área**, a cargo de su responsable.
- README: resumen con los principios y los diagramas de la lección.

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
