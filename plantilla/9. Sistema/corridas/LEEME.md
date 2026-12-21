# corridas/ · quién corrió qué, cuándo y cómo salió

El registro de corridas de la base. **Cada vez que una skill termina** (a mano o como rutina), Claude agrega
una línea con `registrar.py`. Sirve para contestar en segundos:

- ¿Quién corrió esto y cuándo?
- ¿Cómo salió? ¿Qué problemas encontró?
- ¿Qué archivos tocó?
- ¿La rutina de anoche corrió?

No es lo mismo que el log ni que el STATUS:

| Archivo | Qué guarda | Lo escribe |
|---|---|---|
| `log-decisiones.md` del área | Por qué una regla es así | una persona, con Claude |
| `STATUS.md` del área | Cómo está el área hoy | Claude, al cerrar |
| `corridas/` | Cada ejecución de cada skill, una línea | Claude, siempre, al terminar |

## Formato
Un archivo por persona y por mes (`2026-01-ana.jsonl`, `2026-01-rutina-cierre.jsonl`), así dos personas nunca
escriben el mismo archivo a la vez. Cada línea es un JSON:

```
{"cuando": "2026-01-15T19:00:04-03:00", "skill": "cierre", "area": "Administración", "quien": "rutina:cierre",
 "disparo": "rutina", "resultado": "con-problemas", "problemas": ["el STATUS de Ventas cambió mientras escribía"],
 "escribio": ["1. Áreas/Administración/STATUS.md"], "nota": "", "version": "1.3",
 "leyo": ["Administración/conocimiento/plazos.md (validado 2026-02-01)", "2. Recursos/enlaces.md"]}
```

- `version` (opcional, recomendado): la versión de la skill que corrió, la del `version:` de su `SKILL.md`.
- `leyo` (opcional): los archivos que leyó, cada uno con su fecha `validado` si la nota la tiene. Sirve para ver,
  ante una respuesta rara, si usó una nota vencida o una versión vieja de la receta. Lo que sea de
  `solo-dueño/` o esté listado en `datos-sensibles.md` no se anota: `registrar.py` lo cambia por
  `(archivo reservado)`.
- `resultado`: `ok`, `con-problemas` o `fallo`. Si no es `ok`, lleva al menos un problema.
- `quien`: el nombre de la tabla de personas, o `rutina:<nombre>` si corrió sola.
- Nunca datos personales de nadie: ni documentos, ni cuentas, ni contenido de mails.

Cómo se anota:

```
python3 "9. Sistema/corridas/registrar.py" --skill cierre --quien Ana --resultado ok --version 1.3 \
    --leyo "Administración/conocimiento/plazos.md (validado 2026-02-01)" --leyo "2. Recursos/enlaces.md"
```

Sin `--version` ni `--leyo` la línea sale como antes, sin esos dos campos.

## Reglas
- Solo se agrega. Una línea vieja no se edita ni se borra.
- Los archivos de más de un año se mueven a `3. Archivo/corridas/`.
- La skill `mapa` muestra la última corrida de cada skill y de cada rutina; la `auditoria-semanal` cuenta las
  corridas de la semana y lista las que salieron con problemas.
