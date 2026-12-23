# 9. Sistema · no se edita a mano

Esta carpeta hace andar la base: cómo trabaja Claude con el equipo, qué va adentro y qué afuera,
qué corre solo y las skills que mantienen todo ordenado.

**No la edites a mano.** La edita solo el dueño, salvo `corridas/` y `correcciones/`, donde cada persona anota lo suyo. Si algo de acá tiene que cambiar, pedíselo a Claude («cambiá cómo
confirmás antes de mandar un mail»). Claude lo cambia, si quien lo pide tiene permiso, y lo anota.

| Archivo | Qué es |
|---|---|
| `working-preferences.md` | Cómo quiere trabajar el equipo con Claude |
| `arquitectura.md` | Qué va en la base y qué queda en el Drive de trabajo |
| `mapa.md` y `mapa.html` | La base de un vistazo (los genera la skill `mapa`) |
| `leccion.html` | La explicación completa, con dibujos, para leer en el navegador |
| `skills/` | coach, mapa, crear-skill, cierre, auditoria-semanal, ordenar, verificar |
| `rutinas/` | Un archivo por rutina de mantenimiento (las de cada área viven en su carpeta) |
| `datos-sensibles.md` | Qué información puede pasar por Claude, área por área |
| `faq.md` | Preguntas frecuentes: lo que contesta el coach |
| `uso.md` | Si la base se usa: una fila por semana |
| `corridas/` | El registro de corridas: quién corrió qué, cuándo y cómo salió |
| `correcciones/` | Lo que salió mal, por skill o área, y cuántas veces pasó |
| `permisos.md` | Quién ve y quién cambia qué, según el plan del Drive |
| `solo-dueño/` | La vista de personas y permisos. Acceso limitado: solo la abre el dueño |

## Copia de seguridad
- La base es una carpeta del Drive: el Drive guarda el historial de versiones de cada archivo.
- Una vez por mes, el dueño descarga la carpeta entera (o la copia a otra ubicación) y la guarda con la fecha.
- Las claves y conexiones no están en la base: si se pierde la carpeta, se rehacen desde `conexiones.md`.

## Traer una versión nueva de la plantilla
1. Mirar el `CHANGELOG.md` del repositorio para ver qué cambió.
2. Pedirle a Claude que compare `9. Sistema/` de la base con el de la versión nueva.
3. Se actualizan solo los archivos de `9. Sistema/` que no se tocaron acá; los que la organización cambió se
   revisan uno por uno con el dueño.
4. Las áreas, `2. Recursos/` y el `CLAUDE.md` raíz son de la organización: una versión nueva nunca los pisa.
5. Se anota en el log la versión instalada.
