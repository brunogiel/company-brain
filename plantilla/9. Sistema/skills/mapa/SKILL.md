---
name: mapa
description: >
  Arma el mapa de la base: mapa.md (la fuente) y una página para ver toda la base de un vistazo,
  con cada área, sus skills, rutinas y cuándo cambió cada cosa. Usalo cuando alguien diga "mapa",
  "mostrame la base", "qué skills hay", "qué tenemos armado", "actualizá el mapa". Lo corre también
  `cierre`.
version: 1.3
estado: prueba
prueba: 0/4
---

# mapa · la base de un vistazo

## Qué es
Una foto de la base pensada para quien no abre carpetas: el dueño mira la página y ve qué hay, qué
cambió y qué está a prueba. `mapa.md` es la fuente de verdad (lo lee Claude); `mapa.html` es el espejo
para mirar.

## Qué lee y escribe
- **Lee:** nombres, fechas y el encabezado de cada `SKILL.md` (con su `version:`); los `enlaces.md` de cada
  área y `2. Recursos/enlaces.md`; el encabezado (`fuente`, `validado`, `revisar cada`) de las notas de
  `conocimiento/`; y el texto de la base, para buscar CBU, CUIT o claves. Nunca abre archivos de trabajo fuera de la base.
- **Escribe:** `9. Sistema/mapa.md` y `9. Sistema/mapa.html`. Con `--personas`, también
  `9. Sistema/solo-dueño/personas.md` y `personas.html`. Nada más.

## Qué muestra
- **Skills:** una tabla por área con la versión de cada skill (`—` si no la tiene), estado, último cambio y última corrida.
- **Mapa de enlaces:** por área, los enlaces agrupados por subtítulo, con quién los mantiene. Marca en ámbar las
  filas sin link o con un `<...>` sin completar.
- **Notas vencidas:** las notas con `validado` y `revisar cada` que pasaron su plazo, en amarillo, y cuántas
  notas no tienen `fuente:`.
- **CBU, CUIT y claves:** archivo y línea donde quedó uno escrito, sin repetir el valor. Puede marcar de más (el CUIT
  de la propia organización, un número de once cifras que no es CUIT, dos teléfonos seguidos) y no reconoce toda clave
  posible: una de menos de ocho caracteres, o «la clave es» seguido de una palabra sin números, no la ve. Lo decide una persona.
- **Personas y permisos:** solo con `--personas`, y solo para el dueño. Junta la tabla de personas de
  `working-preferences.md`, las tablas «Quién tiene acceso» de cada área y las rutinas que tiene a cargo cada
  persona. El mapa común no incluye personas.

## Regla dura
**El mapa no se edita a mano.** Si algo está mal en el mapa, se arregla la fuente (el `SKILL.md`, la
carpeta) y se vuelve a correr.

## Flujo
1. **[DET]** Correr el script desde la base:
   `python3 "9. Sistema/skills/mapa/mapa.py"`
   Escribe los dos archivos e imprime un resumen (áreas, skills, archivos de trabajo colados, Inbox, notas
   vencidas y sin fuente). Si el dueño pidió la vista de personas: agregar `--personas`.
2. **[LAT]** Si pidieron verlo, o si lo pide el coach en la instalación, mostrar la página: abrir `9. Sistema/mapa.html` o, en Claude, publicarla
   como artefacto para compartir el link con el dueño. Si ya existe ese artefacto, se actualiza el mismo.
3. **[LAT]** Si el resumen marca archivos de trabajo adentro de la base, decirlo y proponer moverlos
   (no se mueven sin OK).
4. **[LAT]** Si marca CBU, CUIT o una clave, decir dónde sin repetir el valor y proponer borrarlo (con OK). Una clave
   además se cambia en el sistema que la dio: ya se sincronizó.

## Cómo se ve un buen resultado
```
mapa: 2 áreas · 10 skills · 0 archivos de trabajo adentro · 0 líneas con CBU, CUIT o claves · 3 en el Inbox · 1 notas vencidas · 0 sin fuente
escrito: .../9. Sistema/mapa.md y mapa.html
```

## Cuándo NO usar
- Para explicar cómo se usa la base: eso es el `coach` (que puede leer el mapa).

## Señales de que salió bien
- [ ] `mapa.md` y `mapa.html` tienen la fecha de hoy.
- [ ] Cada skill del `CLAUDE.md` raíz aparece en el mapa.
- [ ] Si hay archivos de trabajo colados, quedaron nombrados.

## Período de prueba
Al terminar cada uso real: contrastar con este `SKILL.md`, aplicar lo obvio, preguntar lo simple.

Corridas:
