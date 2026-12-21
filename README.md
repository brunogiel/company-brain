# Company Brain

Una base de conocimiento para que una empresa trabaje con Claude sin depender de chats largos.
Es una carpeta en el Drive de la empresa que Claude lee antes de cada tarea: reglas, estado,
decisiones, skills y rutinas. **Guarda solo el motor.** Las planillas, facturas y documentos siguen
donde la empresa ya los tiene; la base sabe dónde están y apunta a ellos.

Es la versión para equipos del [Agentic Second Brain](https://github.com/brunogiel/agentic-second-brain):
menos piezas, una carpeta por área y un coach que le enseña al equipo a sumar sus propias skills.

## La lección
Una lección en castellano, con diagramas, que explica la idea y cómo se usa: [`docs/leccion/es/index.html`](docs/leccion/es/index.html). Bajala y abrila en el navegador.

## Para quién
Una organización o un equipo que ya usa Claude para tareas de todos los días (administración, pagos,
proveedores, soporte) y quiere que eso deje de vivir en chats que se llenan y se olvidan.
Para usarla no hace falta programar: todo se le pide a Claude. Para instalarla hace falta alguien que se
maneje con la app de Claude y con carpetas compartidas; conectar un sistema propio o WhatsApp sí pide a
alguien técnico.

## Cómo se ve

```
<Empresa> Brain/
├── CLAUDE.md                 el mapa y las reglas: Claude lo lee primero
├── 0. Inbox/                 lo que todavía no se decidió
├── 1. Áreas/
│   └── Administración/       CLAUDE.md · STATUS.md · log-decisiones.md
│       ├── conocimiento/     cómo se hace cada cosa
│       ├── skills/           las recetas del área
│       └── rutinas/          lo que corre solo
├── 2. Recursos/
│   ├── enlaces.md            dónde vive cada archivo de trabajo
│   ├── conexiones.md         con qué se conecta Claude y con qué permiso
│   ├── glosario.md
│   └── skills/               las comunes (hoy, WhatsApp por QR)
├── 3. Archivo/               chats viejos, plugins migrados
└── 9. Sistema/               no se toca a mano
    ├── working-preferences.md   cómo quiere trabajar el equipo
    ├── arquitectura.md          qué va adentro y qué afuera
    ├── rutinas/                 una ficha por rutina de la base
    ├── corridas/                quién corrió qué, cuándo y cómo salió
    ├── correcciones/            qué salió mal, por skill, y cuántas veces
    └── skills/                  coach · mapa · crear-skill · cierre ·
                                 auditoria-semanal · ordenar · verificar
```

La idea central: **adentro van las reglas de trabajo; los archivos de trabajo quedan afuera.** La explicación completa está en
[`plantilla/9. Sistema/arquitectura.md`](plantilla/9.%20Sistema/arquitectura.md).

## Antes de instalar
- **Una cuenta de Claude por persona**, de pago y con acceso a Claude Code. Para un equipo, el plan Team
  (un asiento por persona). Los planes personales (Pro y Max) no permiten compartir la cuenta: lo dicen
  sus [términos](https://www.anthropic.com/legal/consumer-terms).
- Una carpeta compartida que se sincronice en cada compu: Google Drive para escritorio, OneDrive o Dropbox.
  La carpeta tiene que estar disponible sin conexión en el disco, no solo en la nube.
- Alguien con permiso para crear carpetas y compartirlas (el dueño de la base).
- Tiempo: copiar la carpeta lleva minutos; la instalación completa con el coach (personas, áreas, enlaces,
  conexiones, mudar chats y la primera skill) lleva uno o dos días de trabajo, más una sesión con el equipo.
- Después, unos minutos por semana del dueño para leer la auditoría y aprobar lo que espera su OK.

## Instalar

1. Copiá la carpeta [`plantilla/`](plantilla/) al Google Drive de la empresa y renombrala
   `<Empresa> Brain`. Quien decide los permisos (el dueño) la comparte con el equipo.
2. En cada compu: Google Drive para escritorio con esa carpeta sincronizada, y la app de Claude
   abriendo esa carpeta en la pestaña **Code**.
3. Abrí una conversación y escribí **«coach»**. El coach guía el resto: completar el `CLAUDE.md`,
   armar las áreas, anotar dónde están los archivos de trabajo y mudar los chats y plugins que ya usan.

### Cómo saber que quedó
- Escribís «coach» y te contesta nombrando a la empresa y sus áreas.
- Pedís algo de un área («¿qué está pendiente en Administración?») y contesta leyendo su `STATUS.md`.
- Corrés la skill `mapa` y lista las 8 skills sin archivos de trabajo adentro.

Si Claude no reconoce la base, revisá que la conversación esté abierta en la carpeta `<Empresa> Brain` y no en una subcarpeta.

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

## Cuándo no conviene
- **Si el equipo usa Claude solo en el navegador o el celu** y no va a abrir Claude Code en una compu: con
  los Proyectos de Claude (instrucciones y archivos compartidos en la web) probablemente alcanza.
- **Si nadie va a hacerse cargo:** la base necesita un dueño que mire la auditoría una vez por semana.
- **Si las tareas con Claude son sueltas** y no se repiten: sin tareas que se repiten no hay skills que armar.
- **Si la información vive en una base de datos o un sistema** y lo que se necesita es consultarla: eso es una
  conexión a ese sistema, no una carpeta de archivos.

## Lo que no hace (todavía)
- Las rutinas corren en la compu de quien las programó: si esa compu está apagada, no corren.
- Desde el celu o el navegador se consulta, pero la base se trabaja desde Claude Code en una compu.
- Las skills nacen a prueba y se aprueban con uso real. Esta versión no trae casos medidos todavía.
- WhatsApp usa una conexión no oficial: hay riesgo de que bloqueen el número.

## Si hacés un fork
No completes `plantilla/` adentro de un fork público: tendrías el organigrama y los links internos de tu
organización en internet. Copiá `plantilla/` a la carpeta compartida y completala ahí.

## Reglas fijas
- Ningún archivo de trabajo entra a la base.
- Nada sale hacia afuera (mail, mensaje, pago, carga en un sistema) sin el OK de una persona.
- `9. Sistema/` no se edita a mano: se le pide el cambio a Claude.

## Contribuir
Ver [CONTRIBUTING.md](CONTRIBUTING.md).

## Licencia
MIT. Ver [LICENSE](LICENSE).
