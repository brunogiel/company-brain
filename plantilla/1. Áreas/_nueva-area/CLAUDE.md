<!-- Plantilla de un área. El coach la copia a `1. Áreas/<Nombre del área>/` y la completa con
     quien la trabaja. Esta carpeta `_nueva-area` queda como molde: no se usa directo. -->

# CLAUDE.md · Área `<nombre>`

## Qué hace esta área
`<dos o tres líneas: qué resuelve, para quién>`

## Quién hace qué
- `<nombre>` · `<rol>` · `<qué decide, qué pide a Claude>`

## Con qué trabaja (todo vive afuera; los links están en `enlaces.md` de esta área)
- `<planilla o sistema>` · `<para qué>`

## Reglas del área
- `<lo que se hace distinto a como dice el sistema, y por qué>`
- `<qué no se toca nunca>`

## Objetivos del área (opcional: el coach la propone cuando el área ya anda)
- `<un objetivo que se pueda comprobar, por ejemplo: ninguna factura queda sin cargar más de 3 días>`

## Quién tiene acceso (opcional: el coach la propone cuando el área ya anda)
Es un reflejo del permiso del Drive, para saber quién trabaja en el área sin abrir la configuración.
El permiso real lo pone el Drive, no esta tabla.

| Persona | Puede |
|---|---|
| `<nombre>` | `<editar o leer>` |

## Skills del área
Una carpeta por skill en `.claude/skills/` de esta área. Claude las descubre por su `description`; no
hay tabla que mantener. La vista con estado y última corrida la arma la skill `mapa`.

## Rutinas del área
Un archivo por rutina en `rutinas/`. La vista de todas las rutinas de la base la arma la skill `mapa`.

## Entradas
- Estado de hoy: `STATUS.md`
- Decisiones con su porqué: `log-decisiones.md`
- Cómo se hace cada cosa: `conocimiento/` (cada nota lleva `fuente:` y `validado:`)
- Dónde está cada archivo de trabajo: `enlaces.md`
- Minutas de reuniones (opcional): `reuniones/`
