# reglas.md · las reglas de anti-slop

> Las lee la skill `anti-slop`. Describen gusto, no reemplazan el criterio. Sacan los tics que delatan
> que un texto lo escribió una máquina. No cambian el mensaje ni la voz de la organización
> (`2. Recursos/voz.md`). Los ejemplos son inventados.

## Cómo se usan las 12 reglas
Las reglas 1 a 5 vienen con su lista y ejemplos. Las reglas 6 a 12 miran el estilo y la estructura.
Después van el grep mecánico, los tres tests de sustancia y el umbral del racimo.

### Regla 1: Reframe ban (negative parallelism)

El patrón "no es X, es Y" es probablemente el tell #1 de texto generado por LLM. Aparece porque el modelo aprendió que crea sensación de profundidad. Es muletilla.

### El patrón a cazar

Cualquier oración, par de oraciones, párrafo o título que:
1. Niegue, minimice o desestime una idea X
2. Y la reemplace con Y

Aplica aunque no aparezca la palabra "no". Aplica cruzando oraciones.

#### Formas obvias

- "Esto no es X. Es Y."
- "No se trata de X. Se trata de Y."
- "Olvidate de X. Pensá en Y."
- "Menos X, más Y."
- "X está muerto. Y es el futuro."
- "La pregunta no es X. La pregunta es Y."
- "El problema no es X. Es Y."
- "Nunca fue sobre X. Siempre fue sobre Y."
- "X parece el problema. El problema real es Y."

#### Formas sneaky (mismo patrón, palabras suaves)

- "A primera vista, X..." (y después pivotea a Y)
- "La mayoría piensa X..." (pivotea)
- "X parece correcto, pero..."
- "Mientras que X aparenta..."

Si después del setup viene "pero / sin embargo / en realidad / lo cierto es / lo que importa es / lo que pasa es", reescribir.

### El fix

Borrar la mitad rechazada. Reescribir solo la afirmación positiva como oración directa.

**Mal:** "No es un problema de productividad. Es un problema de atención."
**Bien:** "El cuello de botella es la atención."

**Mal:** "El dashboard no es una herramienta de reporting. Es un filtro de decisiones."
**Bien:** "El dashboard filtra decisiones."

**Mal:** "La gente culpa al algoritmo. Los datos de input están rotos."
**Bien:** "Los datos de input están rotos."

### Cuándo sí está OK contrastar

Solo para corregir un dato concreto: fecha, número, nombre, alcance, distinción técnica.

- "La reunión es el martes, no el jueves." ✅
- "El archivo pesa 12 MB, no 12 GB." ✅
- "Es deadline civil, no penal." ✅

---

### Regla 2: Verbos metafóricos para trabajo abstracto

Cuando hablás de ideas, estrategia, productos, organizaciones o emociones, ciertos verbos meten metáfora donde no hace falta. Son adornos.

### Lista negra (español)

- destilar
- anclar
- desempacar
- cristalizar
- subrayar (en sentido de "destacar")
- amplificar
- sembrar
- forjar
- tejer
- moldear
- esculpir
- cementar
- tender un puente
- iluminar (en sentido figurado)
- catalizar

### Lista negra (inglés, para texto bilingüe)

- distill, anchor, unpack, crystallize, surface, amplify, channel, frame, map, sharpen, mold, sculpt, cement, bridge, weave, thread, scaffold

### El fix

Usar verbos literales:

- explicar, mostrar, decir, listar, comparar, elegir, sacar, agregar, cambiar, juntar, separar, reducir, fijar, definir, nombrar

**Mal:** "Vamos a destilar los aprendizajes del trimestre."
**Bien:** "Resumimos los 3 aprendizajes del trimestre."

**Mal:** "El producto teje sales y soporte."
**Bien:** "El producto deja que sales y soporte vean las mismas notas del cliente."

---

### Regla 3: Puffery y fake depth con participios

El modelo infla cada hecho normal en algo trascendente. También cuelga participios genéricos al final ("subrayando su importancia") que parecen análisis pero no dicen nada.

### Puffery a cortar

- "un punto de inflexión clave"
- "un momento decisivo"
- "un cambio fundamental"
- "marcando una evolución importante"
- "implicaciones más amplias"
- "sentando las bases para"

Decir el hecho. Que el lector mida el peso.

### Participios decorativos a cortar

- "subrayando su importancia"
- "destacando su significado"
- "reflejando tendencias más amplias"
- "contribuyendo a una historia rica"
- "abriendo el camino para"
- "abriendo la puerta a"

Si el análisis importa, le toca su propia oración con un claim concreto.

**Mal:** "El producto tuvo un crecimiento importante este trimestre, marcando un punto de inflexión clave para la compañía."
**Bien:** "El producto creció 40% este trimestre. Pasamos de 200 a 280 clientes."

---

### Regla 4: Vocabulario muerto

Palabras que en abstracto suenan bien y en concreto no aportan. Si el contexto es técnico/financiero y la palabra es la exacta (ej. "leverage" en finanzas, "harness" cuando hablás de un harness real), están permitidas. El test es: ¿hay una palabra más simple que dice lo mismo sin perder precisión? Si sí, reemplazar.

### Lista corta (las que más aparecen en outputs LLM en español)

- aprovechar (cuando es decorativo, no cuando significa "usar X como palanca")
- potenciar
- impulsar
- robusto
- escalable (fuera de contexto técnico)
- transformador
- disruptivo
- holístico
- sinérgico
- innovador (vacío en 9 de 10 casos)
- pionero
- vanguardia
- fluido / sin fricción
- intuitivo
- empoderar
- visionario
- estratégico (cuando es muletilla)

### Lista corta (inglés, para texto bilingüe)

- leverage (decorativo), unlock, harness, delve, realm, intricate, robust, scalable, holistic, synergize, innovative, transformative, seamless, intuitive, empower, streamline, supercharge, game-changer, cutting-edge

### El fix

Reemplazar con la palabra plana o cortar.

**Mal:** "Vamos a aprovechar la sinergia entre los equipos."
**Bien:** "El equipo de sales y el de producto van a compartir el roadmap del Q2."

---

### Regla 5: Meta-señalización (anunciar lo que vas a decir en vez de decirlo)

Frases que narran el acto de hablar en lugar de hablar. Throat-clearing.

### A cortar

- "te tiro la pregunta directa"
- "sin más rodeos"
- "te dejo planteado"
- "vale la pena destacar que"
- "es importante notar que"
- "dicho esto"
- "para ser claro"

### El fix

Arrancá directo con la idea.

**Mal:** "Sin más rodeos, el problema es la retención."
**Bien:** "El problema es la retención."

---

### Reglas 6 a 12

#### Regla 6: Dialecto ajeno
Los modelos tiran al español neutro o mexicano y eso canta como ajeno en quien escribe en otra variante (se cuela sobre todo al levantar frases de otra fuente). Respetá el dialecto que fija `2. Recursos/voz.md`. Si la organización escribe en rioplatense, por ejemplo, marcá: "en junta" (→ "en la reunión", "cuando nos juntemos"; el verbo "juntarse" sí va), "platicar", "ahorita", "checar", "rentar", "carro", y españolismos como "vale", "tío", "guay", "coger" por agarrar. No autocensures lo neutro que anda bien ("reunión", "charlar", "auto", "ahora"); ante la duda, marcalo en Notas en vez de cambiarlo.

#### Regla 7: Capa de servicio
El texto pide o entrega algo y el modelo le suma amabilidad que no aporta y suele ser falsa.
- **Utilidad inventada:** "los pongo en copia por si necesitás coordinar algo con ellos", cuando no hay nada que coordinar. Si no podés nombrar el caso concreto en que el otro la usaría, es inventada.
- **Promesas absolutas:** "nunca más", "y listo", "en dos minutos y no lo pensás más". Suenan a venta y nadie las cumple.
- **Andamiaje de más:** ofrecer una alternativa está bien; explicar cómo se coordinaría o detallar cada paso de algo que el otro resuelve solo, no. Mal: "Y si te queda más cómodo lo hacemos juntos por teléfono, avisame cuándo podés y te llamo." Bien: "Si te queda más cómodo lo vemos por teléfono, avisame."
- **Explicar el beneficio propio del pedido** en vez de decir qué destraba: "es un minuto tuyo" es una preferencia; "nos permite entregarte el informe antes del cierre del jueves" es una razón.
- **La persona asistente filtrada:** "¿Querés que profundice?", "Avisame si necesitás algo más", "Espero que te sirva", "¡Por supuesto!" al abrir. Le hablan a quien pidió el texto, no al destinatario. Se borran enteras, no se reescriben. Excepción: la frase entre comillas que es lo que *dice la máquina* y ese es el chiste de la pieza.
- No te pases: la regla no dice "no ofrezcas ayuda" ni "escribí seco". Una línea de ofrecimiento va bien; lo que sobra es el andamio alrededor, y tratar al lector como si no pudiera arreglárselas solo es peor que quedarse corto.

#### Regla 8: Forma ampulosa
Cuando hay una palabra simple y una pomposa que significan lo mismo, el modelo agarra la pomposa.
- **Pares:** utilizó → usó · con el fin de, a los efectos de → para · el hecho de que → que · realizó, llevó a cabo → hizo · falleció → murió · en el marco de → en · en virtud de, debido a que → por.
- **Cópula evitada:** "se erige como", "se posiciona como", "funge como", "cuenta con", "constituye", "representa" → "es" o "tiene". Un verbo más específico va solo si agrega información ("la app *reemplaza* la planilla" dice más que "es el reemplazo").

#### Regla 9: Simetría de fórmula
La simetría perfecta es el tell: los trade-offs reales son asimétricos.
- **Regla de tres** que no son tres cosas reales ("rápido, eficiente y confiable"). Si son tres, van tres; lo que se caza es agregar o sacar un ítem para cerrar el ritmo.
- **Anáfora en serie:** tres o más oraciones seguidas que abren igual.
- **Variación elegante:** rotar sinónimos para el mismo referente ("el sistema… la plataforma… la herramienta"). Se varía con un pronombre, nunca con un sinónimo: un referente, un nombre.
- **Tres excepciones que no se marcan:** (1) una tríada cuyo tercer elemento rompe la forma de los otros dos ("es plana, aburrida, y por momentos ni tiene sentido"); (2) un pronombre o artículo repetido al abrir los ítems de una lista; (3) la escalada deliberada del giro en una pieza pública pensada para eso (un post con frases cortas que abren igual a propósito). En mails, reportes y briefs la regla corre entera.

#### Regla 10: Vaguedad con cara de dato
Suena a información y no se puede verificar.
- **Atribución vaga:** "según especialistas", "los estudios muestran", "varias fuentes coinciden" cuando es una sola. Nombrá la fuente con su fecha o borrá la afirmación; no hay tercera opción.
- **Conexión vaga:** "estuvo vinculado a", "participó del proceso de" → afirmá el hecho ("maneja los anuncios").
- **Hedging apilado:** "podría potencialmente", "puede llegar a eventualmente". Queda un solo calificador, el que conserva la incertidumbre real.
- **Disclaimer de corte:** "hasta donde figura en las fuentes disponibles, probablemente…" y después especula. Si el dato no está, decí que no está y pará ahí.

#### Regla 11: Estructura de fórmula
Las reglas anteriores miran la oración; esta mira la forma del documento.
- **Bullets sin verbo:** cinco o más ítems adjetivo + sustantivo que no afirman nada ("Seguimiento confiable · Ruteo optimizado"). No aplica a changelogs, listas de tareas, de parámetros ni de ingredientes.
- **Uniformidad de oración:** todas del mismo largo, sin una corta que corte el ritmo. Se chequea leyéndolo en voz alta.
- **Negrita como tic:** la misma palabra en negrita cada vez que aparece. La negrita que marca el dato que importa en un bloque está bien.
- **Cierre de desafíos y futuro:** "Pese a estos avances, enfrenta desafíos de cara al futuro." Sin un pendiente concreto con nombre, el texto termina en el último hecho.
- **Pregunta retórica de transición:** "¿Y esto qué significa? Significa que…" cuando sirve para pasar de una sección a otra.

#### Regla 12: Jerarquía y procedencia
Mira la pieza larga o visual, no la oración.
- **Un destacado por bloque, como máximo:** una cifra grande, una frase o un hito. Si todo grita, nada se escucha.
- **Procedencia marcada:** lo que salió de buscar afuera se distingue a simple vista de lo propio, y la pieza cierra con las referencias y sus links.

### El grep mecánico (antes de las reglas, no se discute)
Buscá en el texto, literal, restos de copiar y pegar output de un modelo sin limpiarlo: `utm_source=chatgpt.com`, `utm_source=openai`, `referrer=grok.com`, `oaicite`, `citeturn`, `【`, `[cite:`, `attributableIndex`, y placeholders sin completar (`[Tu nombre]`, `[Nombre del cliente]`, `2025-XX-XX`). Cero criterio: si está, se saca, sin preguntar. Es lo más barato de chequear y lo más caro si se escapa en algo que va a un cliente.

### Los tres tests de sustancia
Las reglas miran la forma; estos miran el significado. Corren **después**, sobre lo que las reglas dejaron pasar, y obligan a dejar un artefacto que otro puede releer y discutir.

| Test | La operación | Qué dejás en el output | Hay defecto cuando |
|---|---|---|---|
| **Borrado** | Cortá el fragmento y nombrá qué se perdió | El fragmento cortado + la pérdida | La pérdida es "nada" |
| **Inversión** | Negá la afirmación entera y escribí la negación como oración publicable | La negación escrita | Nadie afirmaría la negación |
| **Extraño** | ¿Podría escribir esto alguien que nunca vio los datos? | El hecho específico que solo vos sabías | No podés nombrar ninguno |

- **Borrado.** "La app centraliza los pedidos, lo que resulta clave para la operación." Cortás la segunda mitad y no se pierde nada: se va.
- **Inversión.** "Este enfoque busca maximizar resultados." La negación sería "busca minimizar resultados": nadie la afirmaría, así que la original no excluye ningún estado del mundo. Una definición no cuenta: invierte a algo que nadie diría y no por eso es vacía.
- **Extraño.** "La tienda muestra resultados prometedores" lo escribe cualquiera; "la tienda vendió 14 mesas en marzo, 3 más que en febrero" solo lo escribe quien miró los datos. Genérico no es lo mismo que simple: "la reunión es el martes" es simple y específico.
- **Dónde corren.** En prosa que afirma (reporte, aviso, brief, propuesta, informe). En una pieza narrativa (post, mail de coordinación, escena) casi no discriminan y "Extraño" falla por construcción, porque esas piezas abren genérico a propósito: ahí corrélos solo sobre las frases de tesis, las que afirman una capacidad o un resultado.
- **La trampa:** negar una palabra en vez de la proposición ("no muy clave"), o cortar un fragmento y reescribir el resto para tapar el hueco. Si hacés eso, el test no corrió.
- **Un hallazgo de sustancia sin su artefacto no se reporta.** Son criterio ordenado, no medición.

### El umbral: la regla del racimo
Una señal suelta no es evidencia de nada, y editar por una sola es como se aplasta la voz. Contá señales después de la calibración de su propia regla (una tríada que pasa la excepción vale cero, no media señal):

| Señales independientes | Qué hacés |
|---|---|
| 0 | No reportás nada |
| 1 | La anotás en una lista aparte (`Para que mires`). **No tocás el texto** |
| 2 | La marcás y decís cuáles |
| 3 o más | Corregís |

- **Independiente = de reglas distintas.** El mismo verbo metafórico tres veces es una señal.
- **Dos hits en la misma oración son uno**, aunque sean de reglas distintas.
- El umbral de marcar y el de corregir son distintos a propósito: una señal suelta casi nunca justifica editar, pero entre las sueltas aparecen cosas groseras y la organización quiere verlas para decidir él.
- Al cerrar, decí cuántas señales contaste y si el racimo daba para marcar o para corregir.
- El grep mecánico queda afuera del umbral: se saca siempre.

### El guion largo (em-dash)
El em-dash (—) metido por todos lados es marca típica de IA. En español, cambialo por coma, punto, dos puntos o paréntesis. En inglés es puntuación normal, dejalo. En texto bilingüe, juzgá por el idioma del bloque.

## El test único
> "¿Suena a algo que esta organización escribiría, o a una IA tratando de sonar humana?"

Si suena forzado, simplificá.

## Cómo no pasarse
- No copies el estilo anti-slop hasta que parezca un sketch: frases cortas sí, todas cortas no.
- No fuerces humor para sonar humano.
- No evites una palabra útil porque está en una lista: si es la palabra exacta, va.
- Escribí natural primero y sacá lo que suene a máquina después.
- Una sola pasada. Si sigue con slop, se reescribe de cero: los loops dan texto cada vez más estéril.
- Si el texto es vago, no es slop: no hay una idea. Decilo en vez de pulir.
