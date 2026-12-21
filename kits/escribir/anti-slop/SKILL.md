---
name: anti-slop
description: >
  Saca del texto el "olor a IA" en una sola pasada, sin cambiar lo que dice. Usalo cuando alguien diga
  "pasalo por anti-slop", "limpiá este texto", "esto suena a IA", "sacale el slop", "revisá cómo suena
  antes de mandarlo", "no me convence cómo quedó". Sirve sobre todo en textos de 150 palabras o más.
version: 1.0
estado: prueba
prueba: 0/3
---

# anti-slop · sacarle el olor a máquina a un texto

## Qué es
Una pasada de higiene. No reescribe el mensaje ni la voz: saca los tics que delatan que el texto lo
escribió una máquina (frases vacías, "no es X, es Y", palabras muertas, amabilidad inventada).
Las reglas completas están en `reglas.md`, en esta misma carpeta.

## Qué lee y escribe
- **Lee:** el texto que le pasan; `reglas.md`; `2. Recursos/voz.md` si existe (para no pisar la jerga
  ni el tono de la organización).
- **Escribe:** nada en archivos. Devuelve el texto limpio y la tabla de cambios en la conversación.

## Regla dura
**Una sola pasada y no es el filtro final.** Si el texto sigue con slop, se reescribe de cero (no se
reinvoca). Y lo que sale a un tercero lo relee una persona antes de mandar.

## Flujo
1. **[DET]** Leé el texto entero y `reglas.md`.
2. **[DET] Grep mecánico:** buscá restos literales de copiar y pegar de un modelo (`utm_source=chatgpt.com`,
   `oaicite`, `citeturn`, `【`) y placeholders sin completar (`[Tu nombre]`, `[Cliente]`, `XX/XX`). Se sacan siempre.
3. **[LAT]** Revisá aparte las dos primeras oraciones (el "no es X, es Y" se cuela ahí) y después las
   12 reglas y el guion largo (em-dash) en texto en español.
4. **[LAT]** Si el texto afirma cosas, corré los tres tests de sustancia (borrado, inversión, extraño).
   Cada hallazgo se muestra con su evidencia: el fragmento cortado o la negación escrita.
5. **[DET] Umbral del racimo:** 0 señales, no se reporta nada; 1 señal, va a «Para que mires» sin tocar
   el texto; 2, se marcan; 3 o más, se corrige. Dos hits en una misma oración cuentan como uno.
6. **[LAT]** Reescribí lo que cruzó el umbral: mismo mensaje, misma voz. Releé el resultado completo
   buscando reframes nuevos que metiste vos y oraciones rotas.
7. **[DET]** Entregá con el formato de abajo.

## Cómo se ve un buen resultado
```
## Versión corregida
{texto limpio}
## Cambios
| # | Antes | Después | Regla |
## Para que mires
Señales sueltas, no toqué el texto: | # | Frase | Patrón |
## Notas
- Señales contadas: N. El racimo daba para marcar / corregir.
```
Ejemplo de cambio: «No es un tema de plazos, es de comunicación» pasa a «El problema es la comunicación».
Si el texto no tiene señales, devuelve `Limpio` con las 3 frases más cerca de una regla y por qué se
descartaron. Un «está bien» sin esa evidencia no vale.

## Cuándo NO usar
- Textos de un par de líneas, código, datos o texto técnico.
- Cuando el problema es que no hay una idea clara: se dice y no se pule.
- Cuando 30 o más frases fallan: se reescribe de cero.

## Señales de que salió bien
- [ ] Cero "no es X, es Y" sin justificar y cero em-dashes en texto en español.
- [ ] Cero frases dirigidas a quien pidió el texto en lugar del destinatario ("¿Querés que profundice?").
- [ ] Mismo mensaje y misma voz; fue una pasada.
- [ ] Si no cambió nada, mostró las 3 frases más cerca del límite.

## Período de prueba
Casos que faltan probar: un mail largo a un cliente; un aviso al equipo; un texto ya limpio (debe mostrar las 3 frases límite).
Corridas: (una línea por uso real: fecha, qué salió, qué se corrigió)
