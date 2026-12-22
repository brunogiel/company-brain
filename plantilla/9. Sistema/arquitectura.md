# arquitectura.md · qué va en la base y qué queda afuera

> La guía que decide dónde vive cada cosa. La leen Claude y el coach cuando aparece un archivo
> nuevo o un caso dudoso. La regla corta: **la base guarda cómo se trabaja; el resultado del
> trabajo vive donde la organización ya lo guarda.**

## Los dos lugares

```
Drive de la organización
├── <Organización> Brain/   ← CÓMO SE TRABAJA (esta carpeta)
│   reglas, estado, decisiones, skills, rutinas, punteros
│
└── <Organización>/         ← DONDE SE TRABAJA (como está hoy, no se reordena)
    planillas, facturas, presupuestos, PDFs, lo que generan las skills
```

Entre los dos hay una **muralla**: ningún archivo de trabajo entra a la base. La base sabe dónde
está cada uno porque lo anota en el `enlaces.md` de cada área (nombre, para qué sirve, link). Lo que usan
todas las áreas va en `2. Recursos/enlaces.md`.

## Por qué separarlos

- **Para el equipo:** nadie ve archivos `.md` mezclados con sus planillas. Trabajan donde siempre.
- **Por permisos:** cada archivo de trabajo conserva sus permisos. Si alguien no tiene acceso a
  una planilla, la base no se la muestra: solo tiene el link.
- **Para Claude:** la base queda chica y encuentra rápido lo que necesita: lee el mapa y el área que toca.
  Un depósito de documentos adentro
  la vuelve lenta y confusa.

## Qué va adentro (✅) y qué afuera (🚫)

| Cosa | Dónde | Por qué |
|---|---|---|
| Cómo trabaja un área, quién hace qué | ✅ `1. Áreas/<área>/CLAUDE.md` | Es regla |
| Qué está pendiente hoy | ✅ `STATUS.md` del área | Es estado |
| Una decisión con su porqué | ✅ `log-decisiones.md` del área | Es historia |
| Reglas de una tarea, casos raros, cómo se hace en un sistema | ✅ `conocimiento/` del área | Es saber |
| Una skill y su script | ✅ `.claude/skills/<skill>/` (raíz o área) | Es cómo se trabaja |
| Qué corre solo y cuándo | ✅ un archivo por rutina en `rutinas/` del área o de `9. Sistema/` | Es cómo se trabaja |
| Dónde está cada planilla o carpeta de trabajo | ✅ `enlaces.md` del área (lo común, en `2. Recursos/enlaces.md`) | Es puntero |
| La minuta de una reunión del área | ✅ `reuniones/` del área (la grabación y la transcripción, afuera con link) | Es fuente |
| Quién corrió qué skill, cuándo y cómo salió | ✅ `9. Sistema/corridas/` (una línea por corrida) | Es trazabilidad |
| Qué salió mal y cuántas veces | ✅ `9. Sistema/correcciones/` (un archivo por skill o área) | Es aprendizaje |
| Planilla, factura, presupuesto, PDF, export | 🚫 Drive de la organización | Es resultado |
| Una planilla nueva que crea una skill | 🚫 Drive de la organización (+ su link en el `enlaces.md` del área) | Es resultado |
| Un chat viejo exportado | ✅ `3. Archivo/` | Es historia de cómo se trabajaba |
| Datos personales, claves, tokens | 🚫 nunca, ni adentro ni en un `.md` | Seguridad |

## Los grises (se deciden con el uso)

| Caso | Decisión | Ejemplo |
|---|---|---|
| Un archivo que una skill lee siempre | Si es regla, adentro en `conocimiento/`; si cambia todos los días, afuera con link | Una tabla de códigos de cuenta (adentro); la lista de saldos del día (afuera) |
| Lo que genera una skill al correr | Afuera, en una carpeta de trabajo que la skill declara en su `SKILL.md`; adentro, solo el resumen en el `STATUS.md` | Un CSV intermedio, un log de la corrida |
| Un caso que no entra en ninguna fila | Se anota en el `log-decisiones.md` del área con la decisión; si se repite, se suma una fila acá | Un PDF modelo que usa una skill para armar un documento |

## Cuando la base es grande
- **Permisos por área en el Drive:** cada carpeta de `1. Áreas/` se comparte con quienes trabajan esa área.
  Los demás no la ven o solo la leen. `9. Sistema/` y `2. Recursos/` los edita solo el dueño. El diseño
  completo, según el plan del Drive, está en `9. Sistema/permisos.md`.
- **Un responsable por área** aprueba lo de su área; el dueño queda para lo común.
- **Logs por año:** cuando un `log-decisiones.md` pasa las 300 líneas, lo viejo se mueve a
  `log-decisiones-<año>.md` en la misma área y el log nuevo arranca con un puntero.
- **Índice de conocimiento:** si `conocimiento/` pasa los 15 archivos, se suma un `INDICE.md` con una línea
  por archivo, para que Claude encuentre rápido.

## Cómo se mantiene ordenado

- `auditoria-semanal` busca archivos de trabajo que se colaron adentro y links rotos en los `enlaces.md`.
- `cierre` escribe lo aprendido en su lugar y deja el `STATUS.md` y el mapa al día.
- Nadie mueve ni renombra carpetas de trabajo desde la base. Si una se mueve, se actualiza el link.
