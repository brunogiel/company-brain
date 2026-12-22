# Kits opcionales

Skills que no vienen instaladas en la base. Se suman cuando un equipo las necesita, con el OK del dueño.
El `coach` las ofrece cuando ve que sirven («¿querés que sumemos el kit de reuniones?»).

| Kit | Skills | Para qué |
|---|---|---|
| [`escribir/`](escribir/LEEME.md) | redactar, anti-slop, last-check, leccion | Textos con la voz de la organización, sin tono a IA, revisados antes de mandar |
| [`reuniones/`](reuniones/LEEME.md) | transcribir, minutas, panel | De una reunión o un audio a tareas y decisiones en el área; revisar una pieza con varias miradas |
| [`mejorar/`](mejorar/LEEME.md) | evaluar-skill, retro, dreaming, prompts | Que las skills mejoren con el uso y el estado se mantenga al día |

## Cómo se instala una skill de un kit
1. Copiar la carpeta de la skill a `.claude/skills/` de la base.
2. Revisar que su `description` tenga las frases con que la pide el equipo: con eso Claude la descubre.
3. Si es una rutina (como `dreaming`), crear también su archivo en `9. Sistema/rutinas/`, apagada (⏸).
4. Probarla con un caso real. Nace a prueba, como cualquier skill.

`.claude/`, `2. Recursos/` y el `CLAUDE.md` raíz los aprueba el dueño.
