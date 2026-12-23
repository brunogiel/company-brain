# Company Brain

Una base compartida para que una organización trabaje con agentes de IA (Claude Code) sin depender de
chats largos. Es una carpeta en el Drive de la organización que Claude lee antes de cada tarea: reglas,
estado, decisiones, skills y rutinas. Desde ahí, Claude usa los conectores (mail, planillas, el sistema de
gestión) y deja un registro de lo que hizo. Las planillas y los documentos siguen donde ya están: la base
sabe dónde viven y apunta a ellos.

![Antes: un chat largo por tarea, que se llena y olvida. Después: la base en tres partes, memoria, manos y registro](docs/img/antes-y-despues.svg)

**La lección completa**, con todos los diagramas: [`docs/leccion/es/index.html`](docs/leccion/es/index.html)
(bajala y abrila en el navegador; también viene adentro de la base, en `9. Sistema/leccion.html`). Este README es el resumen.

## En una mirada
- **Qué hace:** el equipo trabaja con Claude desde una carpeta compartida con las reglas, el estado, las
  decisiones y las recetas de cada área. Claude lee el mail y las planillas, y prepara borradores. Lo que
  sale hacia afuera lo aprueba una persona.
- **Qué cuesta:** una cuenta de Claude de pago por persona que la use ([precios](https://claude.com/pricing)),
  uno o dos días de quien la instala y unos minutos por semana del dueño. La plantilla es gratis (MIT).
- **Qué decide el dueño:** quién es el dueño de la base y su suplente, con qué área se arranca, quién edita
  y quién solo lee, y qué conexiones se habilitan.

## Los problemas que resuelve
- El saber queda atrapado en chats que se llenan, se compactan y se van con quien los abrió.
- Cada persona le explica todo de cero, y el mismo pedido da respuestas distintas.
- Lo que funciona no se comparte, y las reglas nuevas no llegan a los chats viejos.
- Los archivos que arma Claude se desparraman, y nadie sabe qué corre solo ni quién lo revisa.

## Los principios
1. **Cada cosa tiene un solo lugar.** Si un dato vive en dos archivos, con el tiempo se contradicen.
2. **Las reglas de trabajo adentro, los archivos de trabajo afuera.** El equipo no cambia cómo trabaja.
3. **Todo dice de dónde salió.** Cada nota tiene fuente, cada regla quién la pidió, cada corrida qué leyó.
4. **Lo que se sabe tiene fecha.** Una base vieja es peor que no tener base: Claude la lee como verdad.
5. **Cada cosa tiene dueño.** Lo que es de todos no lo actualiza nadie.
6. **Una persona aprueba lo que sale y lo que cambia reglas.** Claude arma borradores; una rutina no cambia reglas.
7. **Toda corrida deja rastro.** Así «¿corrió anoche?» tiene respuesta.
8. **Los permisos los pone el Drive.** Una regla escrita se puede ignorar; un permiso decide qué ve cada uno
   y qué se sincroniza. Ojo: con cuentas de Gmail un Editor puede borrar, y Claude escribe en la copia local
   aunque el Drive no sincronice. Detalle en [`permisos.md`](plantilla/9.%20Sistema/permisos.md).
9. **Se arranca chico y se suma de a poco.** Un área primero; lo demás es opcional y lo propone el coach.

## La muralla: qué entra y qué no

![La base guarda cómo se trabaja; los archivos de trabajo quedan en el Drive de la organización, y la base apunta a ellos](docs/img/muralla.svg)

Adentro van las reglas de trabajo; los archivos de trabajo quedan afuera, con su link en el `enlaces.md`
de cada área. La guía completa: [`plantilla/9. Sistema/arquitectura.md`](plantilla/9.%20Sistema/arquitectura.md).

## Cómo se ve

```
<Organización> Brain/
├── CLAUDE.md                 el mapa y las reglas: Claude lo lee primero
├── 0. Inbox/                 lo que todavía no se decidió
├── 1. Áreas/
│   └── Administración/       CLAUDE.md · STATUS.md · log-decisiones.md
│       ├── conocimiento/     cómo se hace cada cosa (cada nota con fuente y fecha)
│       ├── enlaces.md        dónde están sus archivos de trabajo
│       ├── reuniones/        las minutas del área (opcional)
│       ├── skills/           las recetas del área
│       └── rutinas/          lo que corre solo
├── 2. Recursos/
│   ├── enlaces.md            lo que usan todas las áreas
│   ├── conexiones.md         con qué se conecta Claude y con qué permiso
│   ├── glosario.md
│   └── skills/               las comunes: por ahora, la de WhatsApp por QR
├── 3. Archivo/               chats viejos, plugins migrados
└── 9. Sistema/               lo edita solo el dueño
    ├── working-preferences.md   cómo quiere trabajar el equipo
    ├── leccion.html             la explicación con dibujos
    ├── faq.md                   las dudas de todos los días, que contesta el coach
    ├── arquitectura.md          qué va adentro y qué afuera
    ├── permisos.md              quién ve y quién cambia qué, según el plan del Drive
    ├── rutinas/                 una ficha por rutina de la base
    ├── corridas/                quién corrió qué, cuándo, con qué versión y qué leyó
    ├── correcciones/            qué salió mal, por skill, y cuántas veces
    ├── solo-dueño/              personas y permisos: solo la abre el dueño
    └── skills/                  coach · mapa · crear-skill · cierre ·
                                 auditoria-semanal · ordenar · verificar
```

## Cómo funciona

![Las personas usan Claude desde la app; Claude lee la base y se conecta al mail, las planillas, el sistema de gestión y WhatsApp; las rutinas corren solas](docs/img/como-funciona.svg)

Un ejemplo con el mail: Claude lee, la skill del área sigue sus reglas, arma el borrador, y lo manda una persona.

![El flujo de un mail en cinco pasos](docs/img/un-mail.svg)

## Cuándo no conviene
- **Si el equipo usa Claude solo en el navegador o el celu** y no va a abrir Claude Code en una compu: con
  los Proyectos de Claude (instrucciones y archivos compartidos en la web) probablemente alcanza.
- **Si nadie va a hacerse cargo:** la base necesita un dueño que mire la auditoría una vez por semana.
- **Si las tareas con Claude son sueltas** y no se repiten: sin tareas que se repiten no hay skills que armar.
- **Si la información vive en una base de datos o un sistema** y lo que se necesita es consultarla: eso es una
  conexión a ese sistema, no una carpeta de archivos.

## Antes de instalar
- **Una cuenta de Claude por persona**, de pago y con acceso a Claude Code. Para un equipo, el plan Team
  (un asiento por persona). Los planes personales (Pro y Max) no permiten compartir la cuenta: lo dicen
  sus [términos](https://www.anthropic.com/legal/consumer-terms).
- Una carpeta compartida que se sincronice en cada compu: Google Drive para escritorio, OneDrive o Dropbox.
  La carpeta tiene que estar disponible sin conexión en el disco, no solo en la nube.
- [Python 3](https://www.python.org/downloads/) en cada compu: lo usan el mapa y los registros. En Windows el
  comando es `py` o `python`.
- Alguien con permiso para crear carpetas y compartirlas (el dueño de la base).
- Tiempo: copiar la carpeta lleva minutos; la instalación completa con el coach (personas, áreas, enlaces,
  conexiones, mudar chats y la primera skill) lleva uno o dos días de trabajo, más una sesión con el equipo.
- Después, unos minutos por semana del dueño para leer la auditoría y aprobar lo que espera su OK.

## Instalar

1. Copiá la carpeta [`plantilla/`](plantilla/) al Google Drive de la organización y renombrala
   `<Organización> Brain`. Quien decide los permisos (el dueño) la comparte con el equipo.
2. En cada compu: Google Drive para escritorio con esa carpeta sincronizada, y la app de Claude
   abriendo esa carpeta en la pestaña **Code**.
3. Abrí una conversación y escribí **«coach»**. El coach guía el resto: completar el `CLAUDE.md`,
   armar las áreas, hacer un barrido de las carpetas de trabajo para armar los enlaces de cada área, y mudar
   los chats y plugins que ya usan.

### Cómo saber que quedó
- Escribís «coach» y te contesta nombrando a la organización y sus áreas.
- Pedís algo de un área («¿qué está pendiente en Administración?») y contesta leyendo su `STATUS.md`.
- Corrés la skill `mapa` y lista las 8 skills sin archivos de trabajo adentro.

### La memoria de Claude, apagada
La base es la única memoria. La memoria automática de Claude Code se guarda en cada compu, fuera de la carpeta:
cada persona terminaría con un Claude que sabe cosas distintas.
- La plantilla la apaga con `.claude/settings.json`. Al copiarla, revisá que esa carpeta haya llegado (empieza
  con punto y el Finder de Mac la oculta).
- En cada compu, después de la primera conversación, mirá en la carpeta personal `.claude/projects/` (en Windows,
  `%USERPROFILE%\.claude\projects\`): el proyecto de la base no tiene que tener una subcarpeta `memory/`. Si la
  tiene, apagá la memoria en la configuración de Claude Code de esa compu y borrá la subcarpeta.
- Si además usan el chat de claude.ai, su memoria se apaga aparte, en la configuración de la cuenta.

Para el equipo hay una página con el uso diario: [`plantilla/COMO-USAR.md`](plantilla/COMO-USAR.md).

Si Claude no reconoce la base, revisá que la conversación esté abierta en la carpeta `<Organización> Brain` y no en una subcarpeta.

También anda en Codex y otros asistentes: `AGENTS.md` apunta al mismo `CLAUDE.md`.

### Como plugin (opcional)
El repo también se instala como plugin de Claude Code, con las skills de la base y las comunes:

```
/plugin marketplace add brunogiel/company-brain
/plugin install company-brain@company-brain
```

El plugin trae las skills, no la carpeta: la base sigue viviendo en el Drive. Conviene cuando hay
mucha gente usando la misma configuración.

## Las skills que trae

| Skill | Para qué |
|---|---|
| `coach` | Enseña a usar la base y guía la instalación. Propone un paso por vez. |
| `mapa` | Arma `mapa.md` y una página para ver la base de un vistazo. |
| `crear-skill` | Convierte una tarea que se repite en una skill, con el equipo. |
| `cierre` | Guarda lo que se decidió y aprendió en su lugar. |
| `auditoria-semanal` | Busca desorden y propone arreglos chicos, sin tocar nada. |
| `ordenar` | Propone ordenar una carpeta: duplicados, archivos fuera de lugar. Nunca borra. |
| `verificar` | Revisa un entregable antes de mandarlo: cada dato contra su fuente. |
| `whatsapp` | Conecta un WhatsApp por QR para leer y mandar a mano, siempre con OK. |

Toda skill nace **a prueba** y se aprueba después de usarse de verdad.

### Kits opcionales
En [`kits/`](kits/LEEME.md) hay skills que se suman cuando hacen falta:

| Kit | Skills |
|---|---|
| Escribir | redactar, anti-slop, last-check, leccion |
| Reuniones | transcribir, minutas, panel |
| Mejorar la base | evaluar-skill, retro, dreaming, prompts |

## Lo que no hace (todavía)
- Las rutinas corren en la compu de quien las programó: si esa compu está apagada, no corren.
- Desde el celu o el navegador se consulta, pero la base se trabaja desde Claude Code en una compu.
- Las skills nacen a prueba y se aprueban con uso real. Esta versión no trae resultados medidos en una organización todavía.
- Con cuentas de Gmail no hay rol que edite sin borrar: lo cubren el historial de versiones del Drive y una copia mensual.
- Las conexiones (mail, planillas, un ERP) se arman con los conectores de Claude; la plantilla no trae recetas paso a paso para cada sistema.
- WhatsApp usa una conexión no oficial: hay riesgo de que bloqueen el número.

## Si hacés un fork
No completes `plantilla/` adentro de un fork público: tendrías el organigrama y los links internos de tu
organización en internet. Copiá `plantilla/` a la carpeta compartida y completala ahí.

## Reglas fijas
- Ningún archivo de trabajo entra a la base.
- Nada sale hacia afuera (mail, mensaje, pago, carga en un sistema) sin el OK de una persona.
- `9. Sistema/` no se edita a mano: se le pide el cambio a Claude, y lo aprueba el dueño.
- Cada regla se escribe una sola vez, en su nota de `conocimiento/`; las skills la linkean.

## Contribuir
Ver [CONTRIBUTING.md](CONTRIBUTING.md).

## Licencia
MIT. Ver [LICENSE](LICENSE).
