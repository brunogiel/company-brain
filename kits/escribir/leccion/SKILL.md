---
name: leccion
description: >
  Explica un tema para el equipo en UN solo archivo HTML que se abre con doble click, sin internet.
  Usalo cuando alguien diga "hacé una lección sobre esto", "quiero que el equipo entienda X",
  "explicámelo con dibujos", "armame una lección de este artículo", "explicalo como si no supiera nada".
  Tiene dos modos y se pregunta siempre: a fondo, o nivel cero (muy corta, con dibujos). No arma cursos.
version: 1.0
estado: prueba
prueba: 0/3
---

# leccion · un tema, un HTML

## Qué es
Una lección enseña: deja a quien la lee pudiendo explicarle el tema a otro. Un resumen solo cuenta
qué dice el material. El resultado es un único `.html` autocontenido (sin imágenes ni fuentes de afuera).

## Qué lee y escribe
- **Lee:** el material (texto pegado, archivo o link que se pueda abrir), el `CLAUDE.md` del área
  y su `conocimiento/` para saber qué ya sabe el equipo.
- **Escribe:** `leccion-<tema>.html` (o `leccion-<tema>-nivel-cero.html`) en el `conocimiento/` del
  área, o donde la persona diga. Si el archivo es pesado o se comparte afuera, va a la carpeta de
  trabajo y su link al `enlaces.md` del área.

## Regla dura
**Se lee el material entero y no se inventa nada.** Si no se puede abrir el link, se pide el texto.
Sin datos personales de nadie en la lección: los ejemplos son inventados. Un número que no sale del
material no se escribe, y una referencia dudosa se omite.

## Los dos modos
| | A fondo | Nivel cero |
|---|---|---|
| Para qué | entender el mecanismo y poder discutirlo | que alguien que no sabe nada entienda la idea |
| Texto | lo que el tema pida | ~150 palabras en toda la pieza |
| Unidad | bloques con subtítulos que afirman algo | pantallas: un dibujo grande y una frase |
| Referencias | reales, con una línea de por qué leerlas | ninguna |

Nivel cero no se achica con letra chica: si no entra, se saca contenido. Si el tema no se entiende
sin una precisión que no entra, se dice y se ofrece a fondo. No existe el punto medio.

## Flujo
1. **[DET]** Leé el material entero. El título de un artículo no es el artículo.
2. **[LAT] Preguntas, una sola tanda, máximo 5,** con la opción por defecto primera: ¿a fondo o
   nivel cero? (siempre); qué tiene que poder hacer el equipo después; cuánto sabe ya; si el material
   es ambiguo, de qué trata.
3. **[LAT] Encuadre en una línea:** «La lección es sobre X, entrando por Y, en modo Z. ¿Dale?»
   Esperá el sí antes de escribir.
4. **[LAT] Escribir.** A fondo: apertura con el contexto (2 a 4 oraciones) y la tensión que hace
   interesante el tema; 3 a 6 bloques con subtítulos que afirman algo; cierre que vuelve al contexto y
   resume en 3 a 5 líneas; «Para seguir» con 2 a 4 fuentes reales. Nivel cero: una idea por pantalla, un
   dibujo SVG protagonista, sin jerga.
5. **[DET] Probarla:** abrí el HTML. Buscá `http`, `src=` y `@import`: lo de afuera se saca (salvo links
   de «Para seguir»). Renderizá los dibujos y mirá que no se tapen con el texto. Sin secciones
   vacías ni placeholders.
6. **[DET] Guardar** en la carpeta correcta; nunca en Descargas ni en un temporal.
7. **[LAT] Entregar:** el link, y una línea de qué cubre y qué quedó afuera.

## Cómo se ve un buen resultado
Un HTML que abre con doble click. Los subtítulos, leídos solos, cuentan la lección («El plazo corre
desde la fecha de factura, no desde la de entrega»). Se imprime bien. Si falta saber algo, lo dice.

## Cuándo NO usar
- Para ubicarse en una conversación que se enredó o resumir una reunión: eso es `cierre`.
- Para un instructivo de un proceso del área: va en `conocimiento/` o en una skill.
- Para cursos o series de lecciones: una pieza por pedido.

## Señales de que salió bien
- [ ] Un solo `.html`, sin recursos de afuera, y se abrió antes de entregarlo.
- [ ] Se eligió modo a fondo o nivel cero, y se respetó su límite.
- [ ] Ninguna cifra o cita que no salga del material.
- [ ] Quedó guardado donde la persona lo va a encontrar.

## Período de prueba
Casos que faltan probar: un artículo largo en modo a fondo; un tema del área en nivel cero; un link que no se puede abrir (debe pedir el texto).
Corridas: (una línea por uso real: fecha, qué salió, qué se corrigió)
