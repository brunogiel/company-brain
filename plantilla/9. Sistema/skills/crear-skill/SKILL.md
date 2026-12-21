---
name: crear-skill
description: >
  Arma una skill nueva con el equipo, con la anatomía que funciona, y la deja disparando. Usalo
  cuando alguien diga "armemos una skill", "creá una skill", "quiero automatizar X", "esto lo hago
  siempre", "convertí esto en skill", "que Claude haga esto solo".
estado: prueba
prueba: 0/4
---

# crear-skill · convertir una tarea repetida en una receta

## Qué es
Una skill es una receta escrita (`SKILL.md`) que Claude sigue cuando alguien dice cierta frase.
Esta skill arma una nueva con quien hace la tarea, sin inventar: parte de cómo la hace hoy.

## Qué lee y escribe
- **Lee:** `9. Sistema/arquitectura.md`, el `CLAUDE.md` del área y su `conocimiento/`.
- **Escribe:** `<carpeta de skills>/<nombre>/SKILL.md` (y su script si hace falta), la fila en el
  `CLAUDE.md` raíz y en el `CLAUDE.md` del área, y una entrada en el `log-decisiones.md` del área.

## Regla dura
**Una skill sin fila en el `CLAUDE.md` raíz no existe**: Claude la encuentra por la tabla, no por la
carpeta. El último paso siempre es sumar la fila.

## Antes de empezar: la regla de 3
¿La tarea se hizo al menos 3 veces? Si no, es temprano: ofrecé hacerla a mano y anotarla en
`conocimiento/`. Si sí, esas veces son el material: pedí los mensajes reales o mirá la tarea en vivo.

## Flujo
1. **[LAT] Qué resuelve**, en palabras del trabajo («arma el aviso de pago y lo suma a la planilla»).
2. **[LAT] Las frases reales** con las que la van a pedir. Son las que la hacen disparar.
3. **[LAT] Dónde vive:** de un área → `1. Áreas/<área>/skills/`; común a varias → `2. Recursos/skills/`.
4. **[LAT] Los pasos**, marcados **[DET]** (mecánico: siempre igual, ideal un script) o **[LAT]** (criterio).
   Contar, sumar o cruzar muchas filas es DET: va en un script, no se le pide al modelo.
5. **[LAT] Qué lee y qué escribe**, con el link de cada archivo de trabajo (de `enlaces.md`).
   Lo que genera al correr se guarda **afuera** de la base.
6. **[LAT] Qué nunca hace sin OK** (mandar, pagar, cargar en un sistema). **Si la skill escribe en un sistema
   o en una planilla compartida:** primero muestra lo que va a escribir (prueba en seco), escribe solo con OK
   y deja una línea en el `STATUS.md` del área con qué escribió, dónde y cómo se deshace.
7. **[LAT] 2 o 3 casos de prueba** con su resultado esperado («si digo X, tiene que pasar Y»).
8. **[LAT] Cómo se ve un buen resultado** y 2 o 3 señales binarias de que salió bien.
9. **[DET] Escribir el `SKILL.md`** con la plantilla de abajo, `estado: prueba` y `prueba: 0/N`
   (N = 3 si es simple · 4 si tiene script o la usa una rutina · 5 si toca algo de afuera).
10. **[DET] Sumar la fila** en el `CLAUDE.md` raíz y en el del área. Anotar en el log del área.
11. **[LAT] Probarla** con los casos del paso 7 en una conversación nueva. Antes de darla por hecha,
    preguntá «¿cuándo usarías esta skill?»: si la respuesta no matchea las frases reales, ajustá el `description`.

## Plantilla del SKILL.md
```
---
name: <nombre-en-minúsculas>
description: >
  <qué hace en una línea>. Usalo cuando alguien diga "<frase 1>", "<frase 2>", "<frase 3>".
estado: prueba
prueba: 0/<N>
---

# <nombre> · <qué resuelve>

> Correcciones abiertas: `python3 "9. Sistema/correcciones/registrar.py" --listar <nombre>`. Leelas antes de cambiar esta skill.

## Qué lee y escribe
- Lee: <archivo y link>
- Escribe: <archivo y link>  (lo que genera, afuera de la base)

## Regla dura
<lo que nunca hace sin OK>

## Flujo
1. [DET] <paso>
2. [LAT] <paso>

## Cómo se ve un buen resultado
<ejemplo corto de lo que devuelve>

## Al terminar
[DET] Registrar la corrida: `python3 "9. Sistema/corridas/registrar.py" --skill <nombre> --quien <persona>
--resultado ok|con-problemas|fallo [--problema "..."] [--escribio "<archivo>"]`

## Señales de que salió bien
- [ ] <señal binaria>

## Cuándo NO usar
- <borde>

## Período de prueba
Casos que faltan probar: <lista>
Corridas: (una línea por uso real: fecha, qué salió, qué se corrigió)
```

## Período de prueba (cómo se mueve)
- Cada uso real suma uno (`1/N`, `2/N`…); las corridas se ven en `9. Sistema/corridas/`. Lo obvio se corrige solo; lo demás se pregunta.
- Llega a `N/N` sin sorpresas en las dos últimas → `estado: aprobado`, con el OK de quien la usa.
- Si en 30 días no llegó a 3 usos, no se usa: sale de la tabla del `CLAUDE.md` (la carpeta queda).
- Recién aprobada, puede pasar a rutina: su propio archivo en `rutinas/` del área (ver el `LEEME.md` de esa carpeta).

## Errores que evita
- Clonar una skill cambiando un dato: mejor una sola que reciba el dato.
- Mega-skill que hace todo: si una parte sirve sola, va en su propia skill.
- Guardar en la base lo que la skill produce: va afuera, con link.

## Cuándo NO usar
- Para una tarea que se hizo una sola vez.
- Para retocar una skill que ya existe: se le pide el cambio a Claude directo.

## Señales de que salió bien
- [ ] La skill dispara con las frases reales.
- [ ] Tiene su fila en el `CLAUDE.md` raíz y en el del área.
- [ ] Los pasos están marcados DET/LAT y lo que produce queda afuera de la base.
- [ ] Nace con `estado: prueba` y un N elegido a propósito.

## Período de prueba
Al terminar cada uso real: contrastar con este `SKILL.md`, aplicar lo obvio, preguntar lo simple.

Corridas:
