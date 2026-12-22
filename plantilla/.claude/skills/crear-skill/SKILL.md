---
name: crear-skill
description: >
  Arma una skill nueva con el equipo, con la anatomía que funciona, y la deja disparando. Usalo
  cuando alguien diga "armemos una skill", "creá una skill", "quiero automatizar X", "esto lo hago
  siempre", "convertí esto en skill", "que Claude haga esto solo".
ambito: base
version: 1.1
estado: prueba
prueba: 0/4
---

# crear-skill · convertir una tarea repetida en una receta

## Qué es
Una skill es una receta escrita (`SKILL.md`) que Claude sigue cuando alguien dice cierta frase.
Esta skill arma una nueva con quien hace la tarea, sin inventar: parte de cómo la hace hoy.

## Qué lee y escribe
- **Lee:** `9. Sistema/arquitectura.md`, el `CLAUDE.md` del área y su `conocimiento/`.
- **Escribe:** `<carpeta de skills>/<nombre>/SKILL.md` (y su script si hace falta) y una entrada en el
  `log-decisiones.md` del área.

## Regla dura
**La `description` es lo único que Claude ve antes de usar la skill**: dice qué hace y con qué frases
reales se pide. El `name` es igual al de la carpeta y no se repite entre áreas. El último paso siempre es
probar que dispara.

## Versión
La skill nace con `version: 1.0`. Cada cambio sube la versión y se anota en el `log-decisiones.md` del área:
**1.0 → 1.1** si el cambio es chico (una frase, un paso, un ejemplo); **2.0** si cambia qué hace la skill.
La corrida registra con qué versión corrió (`--version`).

## Una regla vive en una sola nota
La skill **no copia reglas**: linkea la nota de `conocimiento/` donde vive la regla («el plazo está en
[plazos](../../../conocimiento/plazos.md)»). Así cambiar una regla es cambiar un archivo. Si la regla no está
en ninguna nota, primero se escribe la nota (con `fuente:` y `validado:`) y después la skill la linkea.

## Antes de empezar: la regla de 3
¿La tarea se hizo al menos 3 veces? Si no, es temprano: ofrecé hacerla a mano y anotarla en
`conocimiento/`. Si sí, esas veces son el material: pedí los mensajes reales o mirá la tarea en vivo.

## Flujo
1. **[LAT] Qué resuelve**, en palabras del trabajo («arma el aviso de pago y lo suma a la planilla»).
2. **[LAT] Las frases reales** con las que la van a pedir. Son las que la hacen disparar.
3. **[LAT] Dónde vive:** de un área → `1. Áreas/<área>/.claude/skills/`; común a varias → `.claude/skills/`.
4. **[LAT] Los pasos**, marcados **[DET]** (mecánico: siempre igual, ideal un script) o **[LAT]** (criterio).
   Contar, sumar o cruzar muchas filas es DET: va en un script, no se le pide al modelo.
5. **[LAT] Qué lee y qué escribe**, con el link de cada archivo de trabajo (de `enlaces.md`).
   Lo que genera al correr se guarda **afuera** de la base.
6. **[LAT] Qué nunca hace sin OK** (mandar, pagar, cargar en un sistema). **Si la skill escribe en un sistema
   o en una planilla compartida:** primero muestra lo que va a escribir (prueba en seco), escribe solo con OK
   y deja una línea en el `STATUS.md` del área con qué escribió, dónde y cómo se deshace.
7. **[LAT] 2 o 3 casos de prueba** con su resultado esperado («si digo X, tiene que pasar Y»).
8. **[LAT] Cómo se ve un buen resultado** y 2 o 3 señales binarias de que salió bien.
9. **[DET] Escribir el `SKILL.md`** con la plantilla de abajo, `version: 1.0`, `estado: prueba` y `prueba: 0/N`
   (N = 3 si es simple · 4 si tiene script o la usa una rutina · 5 si toca algo de afuera).
   Las reglas se linkean a su nota de `conocimiento/`, no se copian.
10. **[DET] Anotarla** en el `log-decisiones.md` del área. Una skill común (`.claude/skills/`) la aprueba el
    dueño: si quien la arma no es el dueño, queda propuesta en `0. Inbox/`. Si el área es nueva o la skill
    abre un tema nuevo, proponer sumarlo a «Qué se le pide» en el `CLAUDE.md` raíz.
11. **[LAT] Probarla** con los casos del paso 7 en una conversación nueva. Antes de darla por hecha,
    preguntá «¿cuándo usarías esta skill?»: si la respuesta no matchea las frases reales, ajustá el `description`.

## Preguntas de prueba (opcional)
De 3 a 10 casos reales con la respuesta que se espera, dentro de la misma skill, en `## Preguntas de prueba`
(«¿Le prometemos entrega en 24 horas?» → no; se dice «entre 2 y 3 días hábiles»). Nadie está obligado a
escribirlas. El coach las sugiere cuando la skill se usa mucho o se corrigió varias veces. Se corren después
de cada cambio (con `evaluar-skill`) y el resultado queda en el registro de corridas.

## Plantilla del SKILL.md
```
---
name: <nombre-en-minúsculas>
description: >
  <qué hace en una línea>. Usalo cuando alguien diga "<frase 1>", "<frase 2>", "<frase 3>".
version: 1.0
estado: prueba
prueba: 0/<N>
---

# <nombre> · <qué resuelve>

> Correcciones abiertas: `python3 "9. Sistema/correcciones/registrar.py" --listar <nombre>`. Leelas antes de cambiar esta skill.

## Qué lee y escribe
- Lee: <archivo y link>
- Escribe: <archivo y link>  (lo que genera, afuera de la base)

## Regla dura
<lo que nunca hace sin OK. Si es una regla del área, linkear su nota de conocimiento/, no copiarla>

## Flujo
1. [DET] <paso>
2. [LAT] <paso>

## Cómo se ve un buen resultado
<ejemplo corto de lo que devuelve>

## Al terminar
[DET] Registrar la corrida: `python3 "9. Sistema/corridas/registrar.py" --skill <nombre> --version <versión>
--quien <persona> --resultado ok|con-problemas|fallo [--problema "..."] [--leyo "<nota>"] [--escribio "<archivo>"]`
(`--leyo`: las notas de conocimiento/ que usó, con su fecha de `validado`.)

## Señales de que salió bien
- [ ] <señal binaria>

## Cuándo NO usar
- <borde>

## Preguntas de prueba   (opcional: de 3 a 10)
1. «<pregunta real>» → <respuesta esperada>

## Período de prueba
Casos que faltan probar: <lista>
Corridas: (una línea por uso real: fecha, qué salió, qué se corrigió)
```

## Período de prueba (cómo se mueve)
- Cada uso real suma uno (`1/N`, `2/N`…); las corridas se ven en `9. Sistema/corridas/`. Lo obvio se corrige solo; lo demás se pregunta.
- Llega a `N/N` sin sorpresas en las dos últimas → `estado: aprobado`, con el OK de quien la usa.
- Si en 30 días no llegó a 3 usos, no se usa: se mueve a `3. Archivo/`.
- Recién aprobada, puede pasar a rutina: su propio archivo en `rutinas/` del área (ver el `LEEME.md` de esa carpeta).

## Errores que evita
- Clonar una skill cambiando un dato: mejor una sola que reciba el dato.
- Mega-skill que hace todo: si una parte sirve sola, va en su propia skill.
- Guardar en la base lo que la skill produce: va afuera, con link.
- Copiar una regla adentro de la skill: se linkea su nota de `conocimiento/`.

## Cuándo NO usar
- Para una tarea que se hizo una sola vez.
- Para retocar una skill que ya existe: se le pide el cambio a Claude directo.

## Señales de que salió bien
- [ ] La skill dispara con las frases reales.
- [ ] El `name` es igual al de la carpeta y no está repetido.
- [ ] Los pasos están marcados DET/LAT y lo que produce queda afuera de la base.
- [ ] Nace con `version: 1.0`, `estado: prueba` y un N elegido a propósito.
- [ ] Ninguna regla está copiada: cada una linkea su nota de `conocimiento/`.

## Período de prueba
Al terminar cada uso real: contrastar con este `SKILL.md`, aplicar lo obvio, preguntar lo simple.

Corridas:
