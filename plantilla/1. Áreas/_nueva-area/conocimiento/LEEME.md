# conocimiento/

Cómo se hace cada cosa en esta área: un `.md` por tema (`pagos.md`, `proveedores.md`,
`como-cargar-en-el-sistema.md`). Reglas, pasos, casos raros y errores que ya pasaron.
Las skills del área leen de acá. No van planillas ni archivos de trabajo (ver `9. Sistema/arquitectura.md`).

## Cómo es una nota
Arriba, la nota lleva tres datos sobre sí misma:

```
---
fuente: reunión de administración del 12-mar · la pidió Ana
validado: 2026-03-12
revisar cada: 90 días
---
# Cheques rechazados
Se le avisa al cliente el mismo día. El mail sale con la plantilla «cheque rechazado».
Si el cliente no responde en 48 horas, se pasa el caso a `<responsable>`.
```

- `fuente:` es obligatoria. Puede ser una reunión, una persona, un documento (con su link) o un chat que se mudó. Sin fuente, la nota no se puede verificar.
- `validado:` la pone Claude con la fecha de creación (AAAA-MM-DD). Cuando alguien revisa la nota, Claude actualiza la fecha.
- `revisar cada:` es opcional. Va en días y sirve para lo que cambia seguido (precios, plazos, proveedores). Si la nota se vence, la `auditoria-semanal` la lista.

## Cada regla se escribe una sola vez
La regla vive en su nota de `conocimiento/`. La skill que la usa linkea la nota; no la copia.
Así, para cambiar una regla se cambia un solo archivo.

## Cómo mudar un chat viejo

Para mudar lo que sabe un chat viejo, pegale este texto en el mismo chat y guardá lo que devuelve acá:

```
Vamos a mudar este chat a una base ordenada. Escribí un archivo .md con todo lo que aprendiste acá:
1. Qué tarea resolvés y quién te la pide.
2. Los pasos, en orden.
3. Las reglas de la organización y por qué (sobre todo lo que se hace distinto a como dice el sistema).
4. Los casos raros y los errores que ya pasaron.
5. Qué planillas, hojas y columnas usás, y dónde están.
No inventes: si algo no está en este chat, no lo pongas.
```
