---
name: prompts
description: >
  Mejora un pedido o las instrucciones de una skill antes de usarlos y entrega un texto terminado,
  listo para pegar. Usalo cuando alguien diga "mejorame este pedido", "armame un prompt para X",
  "optimizá este prompt", "cómo le pido a Claude que...", "revisá las instrucciones de esta
  skill", "dejame esto listo para pegar".
version: 1.0
estado: prueba
prueba: 0/3
---

# prompts · de pedido a medias a texto listo

## Qué es
Toma una idea a medio formar, un borrador desprolijo o las instrucciones de una skill y los deja
como un único texto que se sostiene solo. No hace la tarea: arma el mensaje que la dispara.

## Qué lee y escribe
- **Lee:** el pedido y lo que la persona pegó. Si es una skill, su `SKILL.md`. Si hace falta
  contexto de la organización, el `CLAUDE.md` del área.
- **Escribe:** nada en archivos. Devuelve el texto en el chat, más una línea aparte con lo que asumió.

## Regla dura
**El texto sale terminado, sin huecos.** Nada de `[pegá acá]`, `{tema}` ni `<dato>`. Si falta un dato
que bloquea, se hace UNA pregunta antes de entregar. Los datos de personas, clientes o cuentas no se
copian dentro del texto: se describe qué tipo de dato va y dónde lo busca quien lo use.

## Flujo
1. **[DET]** Leer el pedido entero y todo lo que se pegó.
2. **[LAT]** Nombrar tres cosas: el **objetivo** (qué decisión o resultado tiene que salir), para
   quién es y en qué formato. Si faltan, asumir lo más útil y avisarlo.
3. **[LAT]** Si el objetivo o el criterio de «está bien» no se pueden asumir, preguntar 1 a 3
   cosas y esperar. Si el pedido ya los trae, entregar directo.
4. **[LAT]** Elegir: ¿hay contenido real? Va adentro del texto. ¿Solo se describió una clase de tarea?
   El texto le pide a quien lo reciba que pregunte lo que falta.
5. **[LAT]** Escribir con estas movidas: decir qué hacer (no solo qué evitar) y para qué; poner el
   material largo arriba y la tarea abajo; sumar una instrucción de chequeo si hay números, plata o
   decisiones; usar secciones solo si el pedido es complejo.
6. **[DET]** Repasar: cero huecos, ningún dato personal, ningún nombre de herramienta que ate el texto a una sola.
7. **[DET]** Entregar el texto en un bloque cercado para copiar.

## Cómo se ve un buen resultado
Pedido: «armame algo para que Claude me ayude con el mail a un proveedor que atrasó una entrega».
```
Necesito escribir un mail a un proveedor que atrasó una entrega. El tono es firme y cordial; el
objetivo es conseguir una nueva fecha por escrito. Antes de redactar, preguntame la fecha
prometida, la fecha real y qué impacto tuvo. Después escribí un mail de menos de 120 palabras, con
asunto, y marcá si algún dato que te di parece inconsistente.
```
Asumí: relación comercial de largo plazo, por eso el tono cordial.

## Cuándo NO usar
- La persona pregunta qué hace esta skill: se responde, no se devuelve un bloque.
- Pide que se haga la tarea y no el mensaje: se hace la tarea.
- El pedido ya es claro y corto: mandarlo así.
- Para cambiar una skill ya aprobada: el cambio pasa por `evaluar-skill` y el OK del dueño.

## Señales de que salió bien
- [ ] Un solo bloque, copiable, sin huecos.
- [ ] Si había contenido, quedó adentro; si faltaba algo crítico, se preguntó o el texto lo pide.
- [ ] Tiene objetivo, para quién y formato de salida.
- [ ] No lleva datos personales ni nombres reales.
- [ ] Sin em-dashes en el texto en español.

## Período de prueba
Casos que faltan probar: instrucciones de una skill existente · pedido muy vago que requiere preguntas.

Corridas:
