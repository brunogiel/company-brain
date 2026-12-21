# datos-sensibles.md · qué información puede pasar por Claude

> Lo completa el dueño al instalar, área por área. Claude lo lee antes de abrir un archivo o una conexión
> que puede traer datos de personas. Si una categoría no está decidida, Claude pregunta antes de seguir.

## Las tres categorías

| Categoría | Qué es | Puede pasar por Claude | Puede quedar escrito en la base |
|---|---|---|---|
| Pública | Lo que la organización ya muestra afuera: precios de lista, horarios, servicios | Sí | Sí |
| Interna | Cómo se trabaja: procesos, plazos, proveedores habituales, montos agregados | Sí | Sí, sin datos de personas |
| Restringida | Datos de personas (DNI, CUIT, cuentas, salud, sueldos), datos de clientes, contratos, claves | Solo si el área lo permite abajo, y solo para la tarea del momento | **Nunca** |

## Por área

| Área | Qué datos restringidos toca | ¿Pueden pasar por Claude? | Cuenta y plan permitidos | Quién decidió |
|---|---|---|---|---|
| `<área>` | `<ej.: facturas con CUIT de proveedores>` | `<sí, para armar el pago / no>` | `<asientos del plan de la organización>` | `<dueño>` |

## Reglas
- Lo restringido se lee donde vive y no se copia: ni a la base, ni a una planilla nueva, ni a un borrador
  que no lo necesita.
- Si una regla necesita un ejemplo, se usa uno inventado.
- Si una organización tiene obligaciones legales sobre datos personales (por ejemplo, la ley de protección de
  datos de su país o reglas de su profesión), el dueño las anota acá con lo que implican para Claude.

## Archivos reservados
Los archivos o carpetas listados acá entre comillas invertidas nunca se nombran en el registro de corridas:
`registrar.py` los anota como «(archivo reservado)». `9. Sistema/solo-dueño/` ya está reservada siempre.

- `<ruta de un archivo o carpeta con datos sensibles, si hay>`
