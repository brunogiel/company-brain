# Kit reuniones

Para el equipo que graba o anota reuniones y quiere que lo acordado no se pierda: pasar el audio a
texto, sacar las tareas y decisiones, y revisar una pieza antes de mandarla. Las transcripciones y
grabaciones quedan **afuera** de la base, con su link. Adentro va la minuta (texto corto) en
`1. Áreas/<área>/reuniones/AAAA-MM-DD-tema.md`, lo decidido en el log del área y el estado.

## Las skills

| Skill | Para qué | Frases |
|---|---|---|
| `transcribir` | Audio o video a texto, en la compu, sin nube. El texto va a la carpeta de trabajo. | «transcribime este audio», «pasá la grabación a texto» |
| `minutas` | De la transcripción a tareas, decisiones tomadas, pendientes y preguntas. Muestra el ruteo y escribe con OK. | «armá la minuta», «qué decidimos» |
| `panel` | De 2 a 5 revisores con lentes distintas miran la misma pieza. Gasta varios agentes. | «paneá esto», «miralo desde varios ángulos» |

Orden típico: `transcribir`, después `minutas`; `panel` aparte, antes de mandar algo importante.

## Instalar
1. Copiá las carpetas `transcribir/`, `minutas/` y `panel/` a `.claude/skills/`
   (o a `1. Áreas/<área>/.claude/skills/` si solo las usa un área).
2. Ajustá la `description` de cada una con las frases reales del equipo: con eso Claude la descubre.
3. `.claude/skills/` de la raíz la cambia solo el dueño: pedile el OK, o dejá la propuesta en `0. Inbox/`.
4. Anotá en el `enlaces.md` del área la carpeta de trabajo donde van las transcripciones, y creá `reuniones/` en el área si va a guardar minutas.
5. Cada skill nace con `estado: prueba`. Pasa a aprobada cuando llega a `N/N` usos sin sorpresas.

`transcribir` instala `ffmpeg` y Whisper en la compu de quien lo usa: cada persona lo hace una vez.
