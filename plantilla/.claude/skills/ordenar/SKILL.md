---
name: ordenar
description: >
  Propone ordenar una carpeta (de la base o de trabajo): detecta duplicados, versiones repetidas,
  archivos de trabajo que se colaron en la base y cosas sin lugar, y arma un plan. Nunca borra y
  no mueve nada sin OK. Usalo cuando alguien diga "ordená esta carpeta", "limpiá X", "hay un lío
  en la carpeta de facturas", "qué sobra acá", o cuando la auditoria-semanal marque desorden.
ambito: base
version: 1.0
estado: prueba
prueba: 0/4
---

# ordenar · limpiar una carpeta sin perder nada

## Qué es
Una pasada sobre UNA carpeta que la deja ordenada en dos tiempos: primero un plan, después (con OK)
los movimientos. La parte mecánica la hace Claude; lo dudoso lo decide una persona.

## Qué lee y escribe
- **Lee:** la carpeta que se nombra (nombres, tamaños, fechas; el contenido solo para comparar duplicados)
  y `9. Sistema/arquitectura.md` para saber qué va en la base y qué afuera.
- **Escribe:** después del OK, mueve archivos **dentro de esa misma carpeta** a `_revisar/` y `_borrar/`,
  y anota en el `log-decisiones.md` del área qué se movió. Si un archivo de trabajo estaba en la base,
  propone su lugar afuera y su fila en el `enlaces.md` del área.

## Reglas duras
1. **Nunca borra.** Lo que parece basura va a `_borrar/` y lo borra una persona.
2. **Nada se mueve sin OK**, y nunca fuera de la carpeta, salvo un archivo de trabajo colado en la base
   que vuelve a su carpeta de trabajo (con OK).
3. **Ante la duda, se conserva:** va a `_revisar/`, no a `_borrar/`.
4. **Una regla de contenido le gana al detector de duplicados:** una factura con copia `(1)` no se
   descarta por duplicada si es la única con ese número.
5. **Sin datos personales en las reglas:** se clasifica por tipo de documento, no por quién es.

## Flujo
1. **[DET] Escanear** la carpeta indicada (primer nivel y subcarpetas chicas).
2. **[DET] Detectar:** duplicados por contenido, versiones `archivo (1)`, ZIPs ya descomprimidos,
   archivos de trabajo dentro de la base, archivos sin tocar hace más de un año.
3. **[LAT] Armar el plan** y mostrarlo, sin tocar nada:
   - cuántos archivos van a cada destino y cuánto pesan;
   - los 10 candidatos a `_borrar/` más pesados;
   - lo que no matcheó nada, con un destino propuesto para cada uno.
4. **[LAT] Esperar el OK**, ítem por ítem o «todo menos X».
5. **[DET] Aplicar** lo aprobado. Si un archivo ya no está, lo saltea con un aviso.
6. **[DET] Anotar** en el log del área qué se movió y actualizar `enlaces.md` si cambió algún link.

## Cómo se ve un buen resultado
```
Carpeta: Facturas proveedores 2026 · 214 archivos
- 18 duplicados exactos → _borrar/ (40 MB)
- 9 versiones «(1)» de facturas que ya están → _borrar/
- 6 sin lugar claro → _revisar/ (lista abajo)
- 0 archivos de trabajo adentro de la base
¿Aplico? Decime qué sí y qué no.
```

## Cuándo NO usar
- Para reorganizar todo el Drive de la organización de una: se va de a una carpeta.
- Para borrar: eso lo hace una persona desde `_borrar/`.

## Señales de que salió bien
- [ ] Cero archivos borrados y cero movidos fuera de la carpeta sin OK.
- [ ] Lo dudoso quedó en `_revisar/`, no en `_borrar/`.
- [ ] El movimiento quedó anotado en el log del área.

## Período de prueba
Al terminar cada uso real: contrastar con este `SKILL.md`, aplicar lo obvio, preguntar lo simple.

Corridas:
