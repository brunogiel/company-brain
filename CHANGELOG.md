# Changelog

## 0.5.0 · 2026-12-23
- **Preguntas frecuentes** (`9. Sistema/faq.md`): 33 dudas de todos los días con respuesta corta: cerrar y archivar
  un chat, que algo quede como regla, el cartel de permiso, el límite de uso, una cuenta por persona.
- **`coach` 1.3:** busca primero en el FAQ. Si no está, contesta con lo que hay en la base y anota la pregunta en
  `0. Inbox/`, sin datos personales.
- **El `CLAUDE.md` raíz manda al FAQ** ante cualquier duda de uso, aunque nadie escriba «coach». Sin esa regla, Claude
  contestaba de memoria y a veces mal (por ejemplo, que archivar borra el chat).
- **`auditoria-semanal` 1.2:** junta las preguntas sin respuesta y propone cuáles sumar al FAQ. Decide el dueño.
- **Permisos:** `0. Inbox/` se comparte con edición para todo el equipo. Antes, la propuesta de alguien con permiso
  de Lector quedaba en su compu y no le llegaba a nadie. Si ya ordenaste los permisos, cambialo en el Drive.

## 0.4.1 · 2026-12-22
- **`mapa` 1.3, se le escapaban CBU y claves:** ahora también avisa un CBU escrito en grupos (4-4-4-4-4-2, 12-10
  y otros), una clave en negrita (`**Clave:** ...`), una con palabras en el medio («la clave de `<sistema>` es ...»)
  y una de una sola palabra sin números. Sigue sin repetir el valor.

## 0.4.0 · 2026-12-22
- **Windows:** los scripts escriben en UTF-8 (listar correcciones fallaba con «⚠»), las rutas con `\` ya no
  esquivan el filtro de archivos reservados del registro, y se avisa que el comando es `py` o `python`.
- **CBU, CUIT y claves:** el mapa avisa en qué archivo y línea quedó uno escrito, sin repetirlo. Regla nueva: los
  datos se consultan en su planilla o sistema y no se copian a la base.
- **Una sola memoria:** `.claude/settings.json` apaga la memoria automática de Claude Code. Regla nueva:
  buscar antes de preguntar, decir de dónde sale cada dato y no inventar.
- **Guía de uso:** `COMO-USAR.md`, una página para el equipo. El README y el coach explican cómo revisar que
  la memoria de Claude quede apagada.
- **Una tarea, una conversación:** Claude propone abrir una nueva cuando cambia la tarea o el chat es largo.
- El mapa lee archivos guardados con BOM (algunos editores de Windows) sin perder su descripción.

## 0.3.1 · 2026-12-21
Sale de probar la base con cinco organizaciones inventadas.
- **La lección viene adentro de la base** (`9. Sistema/leccion.html`) y suma una sección sobre las páginas.
- **`coach` 1.1:** muestra la lección, el mapa y los permisos, de a una página; dice cuánto falta; decide los datos
  sensibles de cada área antes de la primera skill; pide links del Drive en vez de rutas de la compu.
- **`cierre` 1.1:** si `9. Sistema/` es de solo lectura para quien cierra, termina bien y avisa que falta el mapa.
- **`mapa` 1.1:** ya no corta con un error sin permiso de escritura; cuenta los ítems de la lista del Inbox; nombra
  los archivos de trabajo que se colaron y reconoce más tipos; arregla comillas y rutinas sin corridas.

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
