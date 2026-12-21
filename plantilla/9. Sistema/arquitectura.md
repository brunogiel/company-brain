# arquitectura.md · qué va en la base y qué queda afuera

> La guía que decide dónde vive cada cosa. La leen Claude y el coach cuando aparece un archivo
> nuevo o un caso dudoso. La regla corta: **la base guarda cómo se trabaja; el resultado del
> trabajo vive donde la empresa ya lo guarda.**

## Los dos lugares

```
Drive de la empresa
├── <Empresa> Brain/        ← EL MOTOR (esta carpeta)
│   reglas, estado, decisiones, skills, rutinas, punteros
│
└── <Empresa>/              ← DONDE SE TRABAJA (como está hoy, no se reordena)
    planillas, facturas, presupuestos, PDFs, lo que generan las skills
```

Entre los dos hay una **muralla**: ningún archivo de trabajo entra a la base. La base sabe dónde
está cada uno porque lo anota en `2. Recursos/enlaces.md` (nombre, para qué sirve, link).

## Por qué separarlos

- **Para el equipo:** nadie ve archivos `.md` mezclados con sus planillas. Trabajan donde siempre.
- **Por permisos:** cada archivo de trabajo conserva sus permisos. Si alguien no tiene acceso a
  una planilla, la base no se la muestra: solo tiene el link.
- **Para Claude:** la base queda chica y se lee entera en cada conversación. Un data lake adentro
  la vuelve lenta y confusa.

## Qué va adentro (✅) y qué afuera (🚫)

| Cosa | Dónde | Por qué |
|---|---|---|
| Cómo trabaja un área, quién hace qué | ✅ `1. Áreas/<área>/CLAUDE.md` | Es regla |
| Qué está pendiente hoy | ✅ `STATUS.md` del área | Es estado |
| Una decisión con su porqué | ✅ `log-decisiones.md` del área | Es historia |
| Reglas de una tarea, casos raros, cómo se hace en un sistema | ✅ `conocimiento/` del área | Es saber |
| Una skill y su script | ✅ `skills/<skill>/` | Es motor |
| Qué corre solo y cuándo | ✅ `rutinas/` del área + `9. Sistema/rutinas.md` | Es motor |
| Dónde está cada planilla o carpeta de trabajo | ✅ `2. Recursos/enlaces.md` | Es puntero |
| Planilla, factura, presupuesto, PDF, export | 🚫 Drive de la empresa | Es resultado |
| Una planilla nueva que crea una skill | 🚫 Drive de la empresa (+ su link en `enlaces.md`) | Es resultado |
| Un chat viejo exportado | ✅ `3. Archivo/` | Es historia de cómo se trabajaba |
| Datos personales, claves, tokens | 🚫 nunca, ni adentro ni en un `.md` | Seguridad |

## Los grises (se deciden con el uso)

| Caso | Decisión | Ejemplo |
|---|---|---|
| Un archivo que una skill lee siempre | Si es regla, adentro en `conocimiento/`; si cambia todos los días, afuera con link | Una tabla de códigos de cuenta (adentro); la lista de saldos del día (afuera) |
| Lo que genera una skill al correr | Afuera, en una carpeta de trabajo que la skill declara en su `SKILL.md`; adentro, solo el resumen en el `STATUS.md` | Un CSV intermedio, un log de la corrida |
| Un caso que no entra en ninguna fila | Se anota en el `log-decisiones.md` del área con la decisión; si se repite, se suma una fila acá | Un PDF modelo que usa una skill para armar un documento |

## Cómo se mantiene ordenado

- `auditoria-semanal` busca archivos de trabajo que se colaron adentro y links rotos en `enlaces.md`.
- `cierre-del-dia` escribe lo aprendido en su lugar y deja el `STATUS.md` y el mapa al día.
- Nadie mueve ni renombra carpetas de trabajo desde la base. Si una se mueve, se actualiza el link.

## Más adelante

Cuando la empresa crezca, la base puede pasar a un repositorio (historial de cada cambio) o a un
plugin de Claude (mucha gente, permisos centralizados). La estructura es la misma: lo que cambia
es dónde vive.
