# correcciones/ · lo que salió mal, para que no vuelva a pasar

Un archivo por dueño: una skill (`aviso-de-pago.md`) o un área (`administracion.md`). Cada fila es una falla:
qué salió mal, dónde, qué cambio la evitaría y **cuántas veces pasó**.

## Cuándo se anota
- Alguien corrige a Claude («no, el CUIT va arriba», «eso no se le manda al cliente»).
- Una corrida sale con problemas o falla (queda también en `corridas/`).
- La auditoría encuentra algo que una skill hizo mal.

Lo anota Claude, en el momento, con `registrar.py`. Si la falla ya está en una fila abierta, no se crea otra:
se suma una vez a esa fila (`--fila N`).

## Qué pasa con las veces
- **1 vez:** queda abierta, con su propuesta.
- **2 veces:** el script avisa que conviene un chequeo automático (un paso fijo en la skill o un script).
- **3 veces o más:** la fila queda ⚠ **reincidente** y va primera en la auditoría del viernes.

## Quién la cierra
El responsable del área (o el dueño, si es de la base) decide: se aplica el cambio y se cierra como
`aplicado`, o se cierra como `descartado` con el motivo. Antes de mejorar una skill, se leen sus correcciones
abiertas: `python3 "9. Sistema/correcciones/registrar.py" --listar <skill>`.

## Diferencia con los otros registros
| Registro | Guarda |
|---|---|
| `corridas/` | Cada ejecución: quién, cuándo, resultado |
| `correcciones/` | Cada falla: qué salió mal, cuántas veces, cómo se evita |
| `log-decisiones.md` | Cada regla nueva y por qué |

Sin datos personales: se describe la falla, no el caso («se mandó el borrador sin el monto», no el nombre del cliente).
